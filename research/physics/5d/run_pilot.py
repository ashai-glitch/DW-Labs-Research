#!/usr/bin/env python3
"""DW-5D-MLTG-001: controlled A/B/C trajectory experiments.
Exploratory numerical models only; not a relativistic geodesic solver.
Requires numpy, scipy, matplotlib.
"""
from __future__ import annotations
import argparse, csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def harmonic_w(s, w0, wd0, omega):
    return w0*np.cos(omega*s) + (wd0/omega)*np.sin(omega*s)

def solve_model(model, mu, eps, alpha, omega, s_end, n, y0, vy0, w0, wd0):
    grid=np.linspace(0.0,s_end,n)
    if model in ("A","B"):
        # Prescribed x: deliberately not a freely evolving central-force orbit.
        def rhs(s,q):
            y,vy=q
            x=s-s_end/2
            w=harmonic_w(s,w0,wd0,omega)
            r2=x*x+y*y+eps*eps
            if model=="B": r2 += alpha*w*w
            return (vy,-mu*y/(r2**1.5))
        sol=solve_ivp(rhs,(0,s_end),(y0,vy0),t_eval=grid,rtol=1e-9,
                      atol=1e-11,max_step=s_end/(n-1))
        s=sol.t; x=s-s_end/2; y,vy=sol.y
        w=harmonic_w(s,w0,wd0,omega)
        vw=-w0*omega*np.sin(omega*s)+wd0*np.cos(omega*s)
        vx=np.ones_like(s); ax=np.zeros_like(s)
    else:
        # C: dynamically evolving softened Newtonian 2D central-force control.
        def rhs(s,q):
            x,y,vx,vy=q
            fac=-mu/((x*x+y*y+eps*eps)**1.5)
            return (vx,vy,fac*x,fac*y)
        sol=solve_ivp(rhs,(0,s_end),(-s_end/2,y0,1.0,vy0),t_eval=grid,
                      rtol=1e-9,atol=1e-11,max_step=s_end/(n-1))
        s=sol.t; x,y,vx,vy=sol.y
        ax=-mu*x/((x*x+y*y+eps*eps)**1.5)
        w=harmonic_w(s,w0,wd0,omega)
        vw=-w0*omega*np.sin(omega*s)+wd0*np.cos(omega*s)
    path=np.concatenate(([0.0],np.cumsum(np.sqrt(np.diff(x)**2+
             np.diff(y)**2+np.diff(w)**2))))
    return dict(s=s,x=x,y=y,vx=vx,vy=vy,ax=ax,w=w,vw=vw,path=path,
                r2d=np.sqrt(x*x+y*y),r3d=np.sqrt(x*x+y*y+w*w))

def write_csv(path,d,model,eps,alpha,mu):
    keys=["s","x","y","vx","vy","ax","w","vw","path","r2d","r3d"]
    with open(path,"w",newline="",encoding="utf-8") as f:
        wr=csv.writer(f); wr.writerow(["model","mu","epsilon","alpha"]+keys)
        for i in range(len(d["s"])):
            wr.writerow([model,mu,eps,alpha]+[float(d[k][i]) for k in keys])

def diagnostics(d,model,mu,eps):
    out={"closest_r2d":float(np.min(d["r2d"])),
         "closest_r3d":float(np.min(d["r3d"])),
         "peak_abs_vy":float(np.max(np.abs(d["vy"])))}
    if model=="C":
        r=np.sqrt(d["x"]**2+d["y"]**2+eps**2)
        energy=.5*(d["vx"]**2+d["vy"]**2)-mu/r
        angular=d["x"]*d["vy"]-d["y"]*d["vx"]
        out["energy_peak_to_peak"]=float(np.ptp(energy))
        out["angular_momentum_peak_to_peak"]=float(np.ptp(angular))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",default="dw5d_mltg_output")
    p.add_argument("--mu",type=float,default=1.0)
    p.add_argument("--epsilon",type=float,default=.05)
    p.add_argument("--alpha",type=float,default=1.0)
    p.add_argument("--omega",type=float,default=1.8)
    p.add_argument("--s-end",type=float,default=16.0)
    p.add_argument("--samples",type=int,default=4001)
    p.add_argument("--y0",type=float,default=1.8)
    p.add_argument("--vy0",type=float,default=0.0)
    p.add_argument("--w0",type=float,default=-2.0)
    p.add_argument("--wd0",type=float,default=-1.5)
    p.add_argument("--eps-sweep",type=float,nargs="*",default=[.02,.05,.1,.2])
    p.add_argument("--alpha-sweep",type=float,nargs="*",default=[0,.25,.5,1,2])
    a=p.parse_args()
    if a.epsilon<=0 or a.samples<101 or a.s_end<=0: p.error("epsilon/s-end must be positive; samples >=101")
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    runs={}
    for m in ("A","B","C"):
        d=solve_model(m,a.mu,a.epsilon,a.alpha,a.omega,a.s_end,a.samples,a.y0,a.vy0,a.w0,a.wd0)
        write_csv(out/("model_"+m+".csv"),d,m,a.epsilon,a.alpha if m=="B" else 0,a.mu)
        runs[m]=d
        print(m,diagnostics(d,m,a.mu,a.epsilon))
    rows=[]
    for eps in a.eps_sweep:
        for m in ("A","B"):
            d=solve_model(m,a.mu,eps,a.alpha,a.omega,a.s_end,a.samples,a.y0,a.vy0,a.w0,a.wd0)
            rows.append((m,eps,a.alpha,float(np.min(d["r2d"])),float(np.max(np.abs(d["vy"])))) )
    for alpha in a.alpha_sweep:
        d=solve_model("B",a.mu,a.epsilon,alpha,a.omega,a.s_end,a.samples,a.y0,a.vy0,a.w0,a.wd0)
        rows.append(("B-alpha",a.epsilon,alpha,float(np.min(d["r2d"])),float(np.max(np.abs(d["vy"])))) )
    with open(out/"sensitivity.csv","w",newline="",encoding="utf-8") as f:
        wr=csv.writer(f); wr.writerow(["sweep","epsilon","alpha","closest_r2d","peak_abs_vy"]); wr.writerows(rows)
    fig,axs=plt.subplots(2,2,figsize=(12,9))
    for m,d in runs.items():
        axs[0,0].plot(d["x"],d["y"],label="Model "+m)
        axs[0,1].plot(d["s"],d["w"],label="Model "+m)
        axs[1,0].plot(d["s"],d["r2d"],label="Model "+m)
        axs[1,1].plot(d["s"],d["vy"],label="Model "+m)
    axs[0,0].set(xlabel="x",ylabel="y",title="Projected trajectories")
    axs[0,1].set(xlabel="s",ylabel="w",title="Harmonic coordinate")
    axs[1,0].set(xlabel="s",ylabel="r2D",title="Distance from center")
    axs[1,1].set(xlabel="s",ylabel="vy",title="Transverse velocity")
    for ax in axs.flat: ax.grid(True,alpha=.25); ax.legend()
    fig.suptitle("DW-5D-MLTG-001 — exploratory A/B/C controls")
    fig.tight_layout(); fig.savefig(out/"comparison.png",dpi=160)
    print("Outputs written to:",out.resolve())
    print("Toy models only; not GR geodesics or evidence for an extra dimension.")
if __name__=="__main__": main()
