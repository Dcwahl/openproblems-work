"""General lifting (Lemmas 2+3) and peeling steps on labelled unitaries U : sp_in -> sp_out."""
import numpy as np
from qalg import *

def mu(d, x, y):
    m = np.zeros((d, d), dtype=complex); m[x, y] = 1; return m

def C(U, sp_out, b, x, y):
    return U.conj().T @ embed(mu(sp_out.d(b), x, y), sp_out, [b]) @ U

def pi_map(Wb, off, dK, s):
    out = np.zeros((dK, dK), dtype=complex)
    for j, bl in enumerate(Wb):
        u = bl['units']; tr = np.trace(u[0][0]).real
        for i in range(bl['k']):
            for i2 in range(bl['k']):
                out[off[j] + i, off[j] + i2] = np.trace(u[0][i] @ s @ u[i2][0]) / tr
    return out

def lift_local(x, dO, dD, pif):
    Y = x.reshape(dO, dD, dO, dD)
    dk = pif(np.eye(dD)).shape[0]
    out = np.zeros((dO * dk, dO * dk), dtype=complex)
    for a in range(dO):
        for c in range(dO):
            out[a * dk:(a + 1) * dk, c * dk:(c + 1) * dk] = pif(Y[a, :, c, :])
    return out

def lift(U, sp_in, sp_out, Dl, bx, Xl, by, Yl, other=None, Wo=None, free=(), names=('Kx', 'Ky', 'K0'), log=print):
    """bx/by may be a label (with region Xl/Yl) or a dict {output: its other-labels} (a group sharing one factor)."""
    gx = bx if isinstance(bx, dict) else {bx: list(Xl)}
    gy = by if isinstance(by, dict) else {by: list(Yl)}
    Xl = sorted(set(l for v in gx.values() for l in v), key=sp_in.labels.index)
    Yl = sorted(set(l for v in gy.values() for l in v), key=sp_in.labels.index)
    assert not set(Xl) & set(Yl)
    return _lift(U, sp_in, sp_out, Dl, gx, Xl, gy, Yl, other, Wo, free, names, log)

def _lift(U, sp_in, sp_out, Dl, gx, Xl, gy, Yl, other, Wo, free, names, log):
    """Lemma 2+3. Returns dict(Phi, sp_L, Ut, sp_outL, PhiF). Constrained outputs = sp_out labels not in free."""
    nonD = [l for l in sp_in.labels if l not in Dl]
    dD = sp_in.sub(Dl).dim
    spD = Space([(l, sp_in.d(l)) for l in nonD] + [('D', dD)])     # D merged, last
    Pin = perm_matrix(sp_in, nonD + list(Dl))
    Uq = U @ Pin.conj().T                                          # acts on spD ordering
    cons = [b for b in sp_out.labels if b not in free]
    db = {b: sp_out.d(b) for b in cons}
    def loc(b, labs):
        out = {}
        for x in range(db[b]):
            for y in range(db[b]):
                m, e = local_part(C(Uq, sp_out, b, x, y), spD, labs)
                assert e < 1e-8, (b, labs, e)
                out[(x, y)] = m
        return out
    locg = {b: loc(b, list(r) + ['D']) for g in (gx, gy) for b, r in g.items()}
    def sup_alg(g):
        sl = []
        for b, r in g.items():
            spb = spD.sub(list(r) + ['D'])
            sl += [s for m in locg[b].values() for s in slices(m, spb, list(r))]
        return gen_algebra(sl)
    Sx = sup_alg(gx); Sy = sup_alg(gy)
    cxy = max(np.linalg.norm(a @ b - b @ a) for a in Sx for b in Sy)
    Wx = wedderburn(Sx, dD); Wy = wedderburn(Sy, dD)
    log(f'  lift D={Dl}: dim Sx={len(Sx)} Sy={len(Sy)} [Sx,Sy]={cxy:.1e} blocks x={[(b["k"], b["mult"]) for b in Wx]} y={[(b["k"], b["mult"]) for b in Wy]}')
    offx = np.cumsum([0] + [b['k'] for b in Wx]); offy = np.cumsum([0] + [b['k'] for b in Wy])
    dKx, dKy = int(offx[-1]), int(offy[-1])
    base = {}
    for j, b1 in enumerate(Wx):
        for l, b2 in enumerate(Wy):
            pr = b1['units'][0][0] @ b2['units'][0][0]
            w, v = np.linalg.eigh((pr + pr.conj().T) / 2)
            if (w > 0.5).sum(): base[(j, l)] = v[:, w > 0.5]
    rmax = max(v.shape[1] for v in base.values())
    dK0 = rmax if other is None else db[other] * int(np.ceil(rmax / db[other]))
    Phi = np.zeros((dKx * dKy * dK0, dD), dtype=complex)
    for (j, l), vecs in base.items():
        for i in range(Wx[j]['k']):
            for k in range(Wy[l]['k']):
                for r in range(vecs.shape[1]):
                    ev = Wx[j]['units'][i][0] @ Wy[l]['units'][k][0] @ vecs[:, r]
                    kv = np.zeros(dKx * dKy * dK0, dtype=complex)
                    kv[((offx[j] + i) * dKy + (offy[l] + k)) * dK0 + r] = 1
                    Phi += np.outer(kv, ev.conj())
    log(f'  Phi isometry err {np.linalg.norm(Phi.conj().T @ Phi - np.eye(dD)):.1e}  dims {names}= {dKx},{dKy},{dK0}')
    Kx, Ky, K0 = names
    sp_L = Space([(l, sp_in.d(l)) for l in nonD] + [(Kx, dKx), (Ky, dKy), (K0, dK0)])
    PhiF = np.kron(np.eye(spD.sub(nonD).dim), Phi) @ Pin       # sp_in -> sp_L
    pix = lambda s: pi_map(Wx, offx, dKx, s); piy = lambda s: pi_map(Wy, offy, dKy, s)
    T = {}
    for g, pif, Kn in ((gx, pix, Kx), (gy, piy, Ky)):
        for b, r in g.items():
            dO = spD.sub(list(r)).dim
            T[b] = {k: embed(lift_local(m, dO, dD, pif), sp_L, list(r) + [Kn]) for k, m in locg[b].items()}
    indep = [b for b in cons if b not in gx and b not in gy and b != other]
    for b in indep:
        lb = loc(b, nonD)
        T[b] = {k: embed(m, sp_L, nonD) for k, m in lb.items()}
    if other is not None:
        Xo = [l for l in Wo if l in Xl]; Yo = [l for l in Wo if l in Yl]; Vo = [l for l in Wo if l not in Xl and l not in Yl]
        loc(other, list(Wo) + ['D'])                            # locality check
        # indep outputs must live inside X- or Y-region (so the relative commutant factorises)
        gx_ = [t for b in gx for t in T[b].values()]; gy_ = [t for b in gy for t in T[b].values()]
        gx, gy = gx_, gy_
        for b in indep:
            sup = [l for l in nonD if any(np.linalg.norm(t @ embed(e, sp_L, [l]) - embed(e, sp_L, [l]) @ t) > 1e-8
                                          for t in T[b].values() for e in full_basis(sp_L.d(l)))]
            if not set(sup) & set(Wo): continue
            if set(sup) <= set(Xl): gx += list(T[b].values())
            elif set(sup) <= set(Yl): gy += list(T[b].values())
            else: raise ValueError(('indep output straddles regions', b, sup))
        def rel_comm(gens, reg, sub):
            sp_r = sp_L.sub(reg)
            g_loc = [local_part(g, sp_L, reg)[0] for g in gens]
            basis = [embed(m, sp_r, sub) for m in full_basis(sp_r.sub(sub).dim)]
            cm = commutant_within(g_loc, basis)
            return [local_part(c, sp_r, sub)[0] for c in cm], sp_r.sub(sub).dim
        B1, n1 = rel_comm(gx, list(Xl) + [Kx], Xo + [Kx])
        B2, n2 = rel_comm(gy, list(Yl) + [Ky], Yo + [Ky])
        n3 = sp_L.sub(Vo + [K0]).dim
        W1 = wedderburn(B1, n1); W2 = wedderburn(B2, n2)
        spW = sp_L.sub(Xo + [Kx] + Yo + [Ky] + Vo + [K0])
        PW = embed(Phi @ Phi.conj().T, spW, [Kx, Ky, K0])
        d = db[other]
        theta = {(x, y): np.zeros((spW.dim, spW.dim), dtype=complex) for x in range(d) for y in range(d)}
        sizes = []
        for a in W1:
            for b in W2:
                k1, k2 = a['k'], b['k']; N = k1 * k2 * n3; mult = a['mult'] * b['mult']
                idx = [(i, k, m) for i in range(k1) for k in range(k2) for m in range(n3)]
                E = lambda I, J: np.kron(np.kron(a['units'][I[0]][J[0]], b['units'][I[1]][J[1]]), mu(n3, I[2], J[2]))
                p = np.array([[np.trace(E(J, I) @ PW) / mult for J in idx] for I in idx])
                w, v = np.linalg.eigh(np.eye(N) - (p + p.conj().T) / 2)
                V = v[:, w > 0.5]; m = V.shape[1]; sizes.append((N, m))
                assert m % d == 0, (N, m, d)
                t = m // d
                Es = {(I, J): E(idx[I], idx[J]) for I in range(N) for J in range(N)}
                f = lambda s, u: sum(V[I, s] * np.conj(V[J, u]) * Es[(I, J)] for I in range(N) for J in range(N))
                for x in range(d):
                    for y in range(d):
                        for s in range(t):
                            theta[(x, y)] += f(x * t + s, y * t + s)
        log(f'  extension blocks (N, corner size): {sizes}')
        T[other] = {(x, y): PhiF @ C(U, sp_out, other, x, y) @ PhiF.conj().T + embed(theta[(x, y)], sp_L, spW.labels)
                    for x in range(d) for y in range(d)}
    # checks
    N = sp_L.dim
    herr = 0
    for b in cons:
        Tb = T[b]; d = db[b]
        herr = max(herr, np.linalg.norm(sum(Tb[(x, x)] for x in range(d)) - np.eye(N)))
        for (x, y) in Tb:
            for (y2, z) in Tb:
                herr = max(herr, np.linalg.norm(Tb[(x, y)] @ Tb[(y2, z)] - (Tb[(x, z)] if y == y2 else 0)))
    cerr = max([np.linalg.norm(A @ B - B @ A) for i, b1 in enumerate(cons) for b2 in cons[i + 1:]
                for A in T[b1].values() for B in T[b2].values()] + [0])
    ierr = max(np.linalg.norm(T[b][(x, y)] @ PhiF - PhiF @ C(U, sp_out, b, x, y)) for b in cons for (x, y) in T[b])
    log(f'  lifted algebras: hom err {herr:.1e}, commutation err {cerr:.1e}, intertwining err {ierr:.1e}')
    dB = int(np.prod([db[b] for b in cons]))
    def Theta(m):
        xs, ys = np.nonzero(m); x, y = xs[0], ys[0]
        out = np.eye(N, dtype=complex)
        rx, ry = x, y
        for b in reversed(cons):
            out = T[b][(rx % db[b], ry % db[b])] @ out
            rx //= db[b]; ry //= db[b]
        return out
    Ut, f = implement_hom(Theta, dB, N)
    sp_outL = Space([(b, db[b]) for b in cons] + [('F', f)])
    log(f'  Ut unitary err {np.linalg.norm(Ut @ Ut.conj().T - np.eye(N)):.1e}, dim F = {f}')
    return dict(Phi=Phi, PhiF=PhiF, sp_L=sp_L, Ut=Ut, sp_outL=sp_outL, T=T)

def peel(Ut, sp_L, sp_out, b, Wl, Rname, log=print):
    """Implement output b on wires Wl: Ub : Wl -> b ⊗ R. Returns (Ub, dR, Upp, sp_in'', sp_out'')."""
    d = sp_out.d(b)
    loc = {}
    for x in range(d):
        for y in range(d):
            m, e = local_part(C(Ut, sp_out, b, x, y), sp_L, list(Wl))
            assert e < 1e-8, (b, Wl, e)
            loc[(x, y)] = m
    dW = sp_L.sub(list(Wl)).dim
    Ub, dR = implement_hom(lambda m: loc[tuple(a[0] for a in np.nonzero(m))], d, dW)
    rest = [l for l in sp_L.labels if l not in Wl]
    Ubfull = np.kron(Ub, np.eye(sp_L.sub(rest).dim)) @ perm_matrix(sp_L, list(Wl) + rest)
    V = Ut @ Ubfull.conj().T                       # [b, R] + rest -> sp_out
    others = [l for l in sp_out.labels if l != b]
    Vp = perm_matrix(sp_out, [b] + others) @ V
    h = V.shape[0] // d
    Upp = Vp[:h, :h]
    err = np.linalg.norm(Vp - np.kron(np.eye(d), Upp))
    log(f'  peel {b} on {Wl}: dim {Rname} = {dR}, factorisation err {err:.1e}')
    sp_in2 = Space([(Rname, dR)] + [(l, sp_L.d(l)) for l in rest])
    sp_out2 = sp_out.sub(others)
    return Ub, dR, Upp, sp_in2, sp_out2

def influences(U, sp_in, sp_out):
    res = {}
    for b in sp_out.labels:
        row = {}
        for a in sp_in.labels:
            m = 0
            for Yb in full_basis(sp_out.d(b)):
                Cb = U.conj().T @ embed(Yb, sp_out, [b]) @ U
                for Xa in full_basis(sp_in.d(a)):
                    Xf = embed(Xa, sp_in, [a]); m = max(m, np.linalg.norm(Cb @ Xf - Xf @ Cb))
            row[a] = round(m, 6)
        res[b] = row
    return res

def apply(state, labs, gate, ins, outs):
    perm = [labs.index(l) for l in ins] + [i for i, l in enumerate(labs) if l not in ins]
    Tt = state.transpose(perm)
    din = int(np.prod([Tt.shape[i] for i in range(len(ins))]))
    rest_shape = Tt.shape[len(ins):]
    Tt = (gate @ Tt.reshape(din, -1))
    return Tt.reshape([dd for _, dd in outs] + list(rest_shape)), [l for l, _ in outs] + [l for l in labs if l not in ins]
