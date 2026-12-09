"""Fluxo de carga Newton-Raphson (forma polar) para o STB-9.

Le os dados de barra (DBAR) e de circuitos (DLIN) do arquivo .PWF do ANAREDE e
resolve o fluxo de carga com as mesmas convencoes do programa (base 100 MVA,
carregamento em % calculado como MVA/V sobre a capacidade normal Cn).
Codigo programado (anexo do artigo). Serviu apenas para conferir os resultados do
ANAREDE; todos os valores do artigo vem dos relatorios do ANAREDE. Validado contra RBAR_base.rel e ALL_150.rel (diferencas < 0,001 pu).

Opcoes de fluxo():
  fc       fator de carga por barra, ex.: {7: 1.5, 8: 1.5, 9: 1.5}
  shunt    bancos de capacitores em Mvar (a 1 pu) por barra
  extra_P  injecao ativa adicional em MW por barra (GD/BESS, fp unitario)
  qlim     True aplica os limites de reativo da barra PV (conversao PV->PQ),
           como a opcao QLIM do ANAREDE (a barra de referencia nao e limitada)
"""
import numpy as np

def ler_pwf(path):
    txt = open(path, encoding='latin-1').read().splitlines()
    bars, lins = {}, []
    sec = None
    for l in txt:
        if l.startswith('(') : continue
        s = l.strip()
        if s in ('DBAR','DLIN','DGER','DGLT','DARE','DGBT','TITU','FIM','DCTE','DCAI','DGLT'):
            sec = s; continue
        if s == '99999': sec = None; continue
        def f(a,b):
            v = l[a:b].strip()
            return float(v) if v else 0.0
        if sec == 'DBAR':
            n = int(l[0:5]); tp = l[7].strip() or '0'
            bars[n] = dict(tipo=int(tp), V=f(24,28)/1000 if '.' not in l[24:28] else f(24,28),
                           Pg=f(32,37), Qg=f(37,42), Qmn=f(42,47), Qmx=f(47,52),
                           Pl=f(58,63), Ql=f(63,68), Sh=f(68,73))
        elif sec == 'DLIN':
            lins.append(dict(de=int(l[0:5]), para=int(l[10:15]), R=f(20,26)/100, X=f(26,32)/100,
                             B=f(32,38)/100, tap=f(38,43) or 1.0, Cn=f(64,68), Ce=f(68,72)))
    return bars, lins

def ybus(nb, lins, shunt=None):
    Y = np.zeros((nb,nb), complex)
    for L in lins:
        k, m = L['de']-1, L['para']-1
        y = 1/complex(L['R'], L['X']); t = L['tap']
        Y[k,k] += y/t**2 + 1j*L['B']/2; Y[m,m] += y + 1j*L['B']/2
        Y[k,m] -= y/t; Y[m,k] -= y/t
    if shunt is not None:
        for i,b in enumerate(shunt): Y[i,i] += 1j*b
    return Y

def fluxo(bars, lins, fc=None, Pg=None, shunt=None, Vset=None, qlim=False, extra_P=None, extra_Q=None,
          tol=1e-6, itmax=40, V0=None, th0=None):
    """fc: fator de carga por barra (dict). shunt: Mvar capacitivos a 1 pu por barra (dict).
    extra_P/Q: injecao adicional (MW/Mvar) por barra (GD/BESS). Retorna dict com resultado ou None."""
    nb = len(bars); idx = sorted(bars)
    tipo = np.array([bars[i]['tipo'] for i in idx])
    V = np.array([ (Vset or {}).get(i, bars[i]['V'] if bars[i]['tipo']>0 else 1.0) for i in idx], float)
    if V0 is not None: V = V0.copy(); 
    for j,i in enumerate(idx):
        if tipo[j]>0: V[j] = (Vset or {}).get(i, bars[i]['V'])
    th = np.zeros(nb) if th0 is None else th0.copy()
    fc = fc or {}
    Pl = np.array([bars[i]['Pl']*fc.get(i,1.0) for i in idx])/100
    Ql = np.array([bars[i]['Ql']*fc.get(i,1.0) for i in idx])/100
    Pgs = np.array([ (Pg or {}).get(i, bars[i]['Pg']) if bars[i]['tipo']==1 else 0 for i in idx])/100
    ePg = np.array([(extra_P or {}).get(i,0) for i in idx])/100
    eQg = np.array([(extra_Q or {}).get(i,0) for i in idx])/100
    sh = np.array([(shunt or {}).get(i,0) for i in idx])/100
    Y = ybus(nb, lins, sh); G, B = Y.real, Y.imag
    Qmn = np.array([bars[i]['Qmn'] for i in idx])/100; Qmx = np.array([bars[i]['Qmx'] for i in idx])/100
    Psp = Pgs + ePg - Pl; Qsp = eQg - Ql
    pv = list(np.where(tipo==1)[0]); fixQ = {}
    for outer in range(10):
        pq = [j for j in range(nb) if tipo[j]==0 or j in fixQ]
        npv = [j for j in range(nb) if tipo[j]!=2]
        conv = False
        for it in range(itmax):
            Vc = V*np.exp(1j*th); S = Vc*np.conj(Y@Vc); P, Q = S.real, S.imag
            Qs = Qsp.copy()
            for j,q in fixQ.items(): Qs[j] = q + eQg[j] - Ql[j]
            mis = np.r_[Psp[npv]-P[npv], Qs[pq]-Q[pq]]
            if np.max(np.abs(mis)) < tol: conv=True; break
            # Jacobiano
            n = nb; H=np.zeros((n,n)); N=np.zeros((n,n)); M=np.zeros((n,n)); L=np.zeros((n,n))
            for k in range(n):
                for m in range(n):
                    if k==m:
                        H[k,k] = -Q[k]-V[k]**2*B[k,k]; N[k,k] = (P[k]+V[k]**2*G[k,k])/V[k]
                        M[k,k] = P[k]-V[k]**2*G[k,k]; L[k,k] = (Q[k]-V[k]**2*B[k,k])/V[k]
                    else:
                        a = th[k]-th[m]
                        H[k,m] = V[k]*V[m]*(G[k,m]*np.sin(a)-B[k,m]*np.cos(a))
                        N[k,m] = V[k]*(G[k,m]*np.cos(a)+B[k,m]*np.sin(a))
                        M[k,m] = -V[k]*V[m]*(G[k,m]*np.cos(a)+B[k,m]*np.sin(a))
                        L[k,m] = V[k]*(G[k,m]*np.sin(a)-B[k,m]*np.cos(a))
            J = np.block([[H[np.ix_(npv,npv)], N[np.ix_(npv,pq)]],[M[np.ix_(pq,npv)], L[np.ix_(pq,pq)]]])
            try: dx = np.linalg.solve(J, mis)
            except np.linalg.LinAlgError: return None
            th[npv] += dx[:len(npv)]; V[pq] += dx[len(npv):]
            if np.any(V<0.3) or np.any(~np.isfinite(V)): return None
        if not conv: return None
        if not qlim: break
        Vc = V*np.exp(1j*th); S = Vc*np.conj(Y@Vc)
        Qg = S.imag + Ql - eQg
        changed = False
        for j in pv:
            if j in fixQ: continue
            if Qg[j] > Qmx[j]+1e-6: fixQ[j] = Qmx[j]; changed=True
            elif Qg[j] < Qmn[j]-1e-6: fixQ[j] = Qmn[j]; changed=True
        if not changed: break
    Vc = V*np.exp(1j*th); S = Vc*np.conj(Y@Vc)
    Pg_out = (S.real + Pl - ePg)*100; Qg_out = (S.imag + Ql - eQg)*100
    # fluxos
    fl = []
    for Lr in lins:
        k, m = Lr['de']-1, Lr['para']-1; y = 1/complex(Lr['R'],Lr['X']); t=Lr['tap']; bs=1j*Lr['B']/2
        Ikm = (Vc[k]/t - Vc[m])*y/t + bs*Vc[k]; Imk = (Vc[m]-Vc[k]/t)*y + bs*Vc[m]
        Skm = Vc[k]*np.conj(Ikm)*100; Smk = Vc[m]*np.conj(Imk)*100
        fl.append(dict(de=Lr['de'],para=Lr['para'],Skm=Skm,Smk=Smk,perda=(Skm+Smk),
                       carr=max(abs(Skm)/V[k],abs(Smk)/V[m])/Lr['Cn']*100 if Lr['Cn'] else 0))
    return dict(V=V, th=np.degrees(th), Pg=Pg_out, Qg=Qg_out, fl=fl, fixQ=fixQ,
                perdas=sum(f['perda'] for f in fl), Vrad=th)
