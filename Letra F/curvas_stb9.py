"""Curvas P-V (continuacao parametrizada por V9) e Q-V na barra 9."""
import numpy as np
from fluxo_stb9 import ler_pwf, ybus

def _base(bars, lins, shunt, extra_P):
    idx = sorted(bars); nb=len(idx)
    sh = np.array([(shunt or {}).get(i,0) for i in idx])/100
    Y = ybus(nb, lins, sh)
    Pl = np.array([bars[i]['Pl'] for i in idx])/100; Ql = np.array([bars[i]['Ql'] for i in idx])/100
    Pg = np.array([bars[i]['Pg'] if bars[i]['tipo']==1 else 0 for i in idx])/100
    eP = np.array([(extra_P or {}).get(i,0) for i in idx])/100
    return Y, Pl, Ql, Pg, eP

def pv_curve(bars, lins, shunt=None, extra_P=None, barras=(7,8,9), Q2max=0.96, Vgrid=None):
    """Para cada V9 fixo resolve [theta(2..9), V(3..8 exceto 9), lambda]; Ger2 PV ou Q fixo em Q2max."""
    Y, Pl, Ql, Pg, eP = _base(bars, lins, shunt, extra_P)
    sc = np.zeros(9); sc[[b-1 for b in barras]] = 1
    out = []; x = np.r_[np.zeros(8), np.ones(6), 1.0]  # th1..th8 (barras 2..9), V barras 3..8, lambda
    for V9 in Vgrid:
        for limitado in (False, True):
            def unpack(x):
                th = np.r_[0, x[:8]]; V = np.ones(9); V[2:8] = x[8:14]; V[8]=V9; lam = x[14]
                if limitado: V[1] = x[15]
                return th, V, lam
            def res(x):
                th, V, lam = unpack(x); Vc = V*np.exp(1j*th); S = Vc*np.conj(Y@Vc)
                fac = 1 + (lam-1)*sc
                P = Pg + eP - Pl*fac; Q = -Ql*fac
                r = list(S.real[1:] - P[1:]) + list(S.imag[2:] - Q[2:])  # P barras 2..9, Q 3..9
                if limitado: r.append(S.imag[1] + 0 - Q2max)
                return np.array(r)
            xx = x.copy() if not limitado else np.r_[x[:15], 1.0]
            if limitado and 'xl' in dir(): pass
            ok=False
            for it in range(50):
                F = res(xx)
                if np.max(np.abs(F))<1e-8: ok=True; break
                J = np.zeros((len(F),len(xx))); h=1e-7
                for j in range(len(xx)):
                    d=np.zeros(len(xx)); d[j]=h; J[:,j]=(res(xx+d)-F)/h
                xx = xx - np.linalg.solve(J,F)
            if not ok: continue
            th, V, lam = unpack(xx); Vc=V*np.exp(1j*th); S=Vc*np.conj(Y@Vc)
            Q2 = S.imag[1]
            if not limitado and Q2 > Q2max + 1e-6: continue   # viola limite -> tenta limitado
            if limitado and V[1] > 1.0 + 1e-6: continue       # nao precisava limitar
            out.append(dict(V9=V9, lam=lam, V=V.copy(), Q1=S.imag[0]*100, Q2=Q2*100, lim=limitado))
            x = xx[:15].copy()
            break
    return out

def qv_curve(bars, lins, lam=1.5, shunt=None, extra_P=None, barras=(7,8,9), Q2max=0.96, Vgrid=None):
    """Barra 9 vira PV com compensador fictício: Q necessario (Mvar) para cada V9."""
    Y, Pl, Ql, Pg, eP = _base(bars, lins, shunt, extra_P)
    sc = np.zeros(9); sc[[b-1 for b in barras]] = 1; fac = 1+(lam-1)*sc
    Psp = Pg + eP - Pl*fac; Qsp = -Ql*fac
    out=[]; x=np.r_[np.zeros(8), np.ones(6)]
    for V9 in Vgrid:
        for limitado in (False, True):
            def unpack(x):
                th=np.r_[0,x[:8]]; V=np.ones(9); V[2:8]=x[8:14]; V[8]=V9
                if limitado: V[1]=x[14]
                return th,V
            def res(x):
                th,V=unpack(x); Vc=V*np.exp(1j*th); S=Vc*np.conj(Y@Vc)
                r=list(S.real[1:]-Psp[1:])+list(S.imag[2:8]-Qsp[2:8])
                if limitado: r.append(S.imag[1]-Q2max)
                return np.array(r)
            xx = x.copy() if not limitado else np.r_[x,1.0]; ok=False
            for it in range(50):
                F=res(xx)
                if np.max(np.abs(F))<1e-8: ok=True; break
                J=np.zeros((len(F),len(xx))); h=1e-7
                for j in range(len(xx)):
                    d=np.zeros(len(xx)); d[j]=h; J[:,j]=(res(xx+d)-F)/h
                try: xx=xx-np.linalg.solve(J,F)
                except np.linalg.LinAlgError: break
            if not ok: continue
            th,V=unpack(xx); Vc=V*np.exp(1j*th); S=Vc*np.conj(Y@Vc)
            if not limitado and S.imag[1]>Q2max+1e-6: continue
            if limitado and V[1]>1+1e-6: continue
            out.append(dict(V9=V9, Qc=(S.imag[8]-Qsp[8])*100, lim=limitado)); x=xx[:14].copy(); break
    return out
