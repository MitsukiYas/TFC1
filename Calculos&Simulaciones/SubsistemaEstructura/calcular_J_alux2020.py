"""
Extrae la seccion transversal exacta del perfil Alux 2020 V-slot desde su archivo STEP
y calcula A, Ix, Iy, Wx, Wy y la constante torsional de Saint-Venant J (y modulo Wt)
mediante la funcion de tensiones de Prandtl en dominio doblemente conexo.
"""
import re
import math
import numpy as np
from matplotlib.path import Path
import scipy.sparse as sp
import scipy.sparse.linalg as spla

STEP_PATH = r"c:\Users\Mitsuki\Downloads\3663_2025012894452_2020 V-slot 100mm.STEP"


def parse_step_section(step_path):
    with open(step_path, "r", encoding="latin1") as f:
        raw = f.read()

    entities = {}
    for m in re.finditer(r"#(\d+)\s*=\s*([A-Z0-9_]+)\s*\((.*?)\)\s*;", raw, re.S):
        entities[int(m.group(1))] = (m.group(2), m.group(3))

    def get_point(eid):
        et, a = entities[eid]
        assert et == "CARTESIAN_POINT", et
        nums = re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", a)
        return np.array([float(nums[0]), float(nums[1]), float(nums[2])])

    def get_dir(eid):
        et, a = entities[eid]
        assert et == "DIRECTION", et
        nums = re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", a)
        return np.array([float(nums[0]), float(nums[1]), float(nums[2])])

    def get_vertex(eid):
        et, a = entities[eid]
        assert et == "VERTEX_POINT", et
        pid = int(re.search(r"#(\d+)", a).group(1))
        return get_point(pid)

    # Locate end face at z = +50
    end_face = None
    for eid, (et, a) in entities.items():
        if et == "ADVANCED_FACE":
            refs = [int(x) for x in re.findall(r"#(\d+)", a)]
            surf_id = refs[-1]
            st, sa = entities[surf_id]
            if st == "PLANE":
                ax_id = int(re.search(r"#(\d+)", sa).group(1))
                _, axa = entities[ax_id]
                ax_refs = [int(x) for x in re.findall(r"#(\d+)", axa)]
                pt = get_point(ax_refs[0])
                nz = get_dir(ax_refs[1])
                if abs(abs(nz[2]) - 1.0) < 1e-6 and abs(pt[2] - 50.0) < 1e-4:
                    end_face = (eid, refs[:-1])
                    break

    assert end_face is not None, "No se encontro cara extrema en z=50"

    loops = []
    for bid in end_face[1]:
        bt, ba = entities[bid]
        loop_id = int(re.search(r"#(\d+)", ba).group(1))
        lt, la = entities[loop_id]
        assert lt == "EDGE_LOOP"
        oe_ids = [int(x) for x in re.findall(r"#(\d+)", la)]
        pts = []
        for oe_id in oe_ids:
            oet, oea = entities[oe_id]
            assert oet == "ORIENTED_EDGE"
            ec_id = int(re.search(r"#(\d+)", oea).group(1))
            oe_sense = ".T." in oea
            ect, eca = entities[ec_id]
            assert ect == "EDGE_CURVE"
            ec_refs = [int(x) for x in re.findall(r"#(\d+)", eca)]
            v1 = get_vertex(ec_refs[0])[:2]
            v2 = get_vertex(ec_refs[1])[:2]
            curve_id = ec_refs[2]
            ec_sense = ".T." in eca
            sense = (oe_sense == ec_sense)
            if not sense:
                p_start, p_end = v2, v1
            else:
                p_start, p_end = v1, v2

            ct, ca = entities[curve_id]
            if ct == "LINE":
                pts.append(p_start)
            elif ct == "CIRCLE":
                ax_id = int(re.search(r"#(\d+)", ca).group(1))
                r = float(re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", ca)[-1])
                _, axa = entities[ax_id]
                ax_refs = [int(x) for x in re.findall(r"#(\d+)", axa)]
                c = get_point(ax_refs[0])[:2]
                zdir = get_dir(ax_refs[1])[2]
                # Circle direction: CCW if zdir > 0, CW if zdir < 0
                ccw = (zdir > 0) == sense
                a1 = math.atan2(p_start[1] - c[1], p_start[0] - c[0])
                a2 = math.atan2(p_end[1] - c[1], p_end[0] - c[0])
                if np.linalg.norm(p_start - p_end) < 1e-6:
                    # Full circle
                    da = 2 * math.pi if ccw else -2 * math.pi
                    n_seg = 128
                else:
                    if ccw:
                        da = (a2 - a1) % (2 * math.pi)
                    else:
                        da = -((a1 - a2) % (2 * math.pi))
                    n_seg = max(8, int(abs(da) / (math.pi / 36)))
                angles = np.linspace(a1, a1 + da, n_seg, endpoint=False)
                for ang in angles:
                    pts.append(np.array([c[0] + r * math.cos(ang), c[1] + r * math.sin(ang)]))
            else:
                raise ValueError(f"Tipo de curva no soportado: {ct}")
        loops.append((bt, np.array(pts)))

    return loops


def poly_props(poly):
    """Propiedades geometricas exactas por teorema de Green (poligono cerrado)."""
    x = poly[:, 0]
    y = poly[:, 1]
    x2 = np.roll(x, -1)
    y2 = np.roll(y, -1)
    cross = x * y2 - x2 * y
    A = 0.5 * np.sum(cross)
    if A < 0:
        x = x[::-1]
        y = y[::-1]
        x2 = np.roll(x, -1)
        y2 = np.roll(y, -1)
        cross = x * y2 - x2 * y
        A = 0.5 * np.sum(cross)
    cx = np.sum((x + x2) * cross) / (6.0 * A)
    cy = np.sum((y + y2) * cross) / (6.0 * A)
    # Moments about origin
    Ix0 = np.sum((y**2 + y * y2 + y2**2) * cross) / 12.0
    Iy0 = np.sum((x**2 + x * x2 + x2**2) * cross) / 12.0
    return A, cx, cy, Ix0, Iy0


def solve_prandtl_torsion(inside_mask, hole_mask, h):
    """
    Resuelve la funcion de Prandtl nabla^2(phi) = -2 en dominio doblemente conexo:
      - phi = 0 en borde exterior
      - phi = C1 en el hueco (constante incognita)
    Metodo variacional (energia complementaria):
      phi = phi0 + C1 * phi1
      nabla^2(phi0) = -2,  phi0=0 en ext y hueco
      nabla^2(phi1) =  0,  phi1=0 en ext, phi1=1 en hueco
    Maximizar J(phi) = 2*int(phi dA) + 2*C1*A_hole - int(|grad phi|^2 dA) respecto a C1:
      d/dC1 [ 2*C1*int(phi1 dA) + 2*C1*A_hole - 2*C1*int(grad phi0 . grad phi1) - C1^2*int(|grad phi1|^2) ] = 0
    Como int(grad phi0 . grad phi1) = -int(phi1 * nabla^2 phi0) = 2*int(phi1 dA):
      C1 = (2*int(phi1 dA) + 2*A_hole - 2*int(phi1 dA)) / ... espera, verifiquemos con Green:
    Energia potencial elastica en torsion (principio de minima energia complementaria):
      Pi(phi) = 0.5 * int_Omega |grad phi|^2 dA - 2 * int_Omega phi dA - 2 * C1 * A_hole
    Sustituyendo phi = phi0 + C1 * phi1:
      dPi/dC1 = int_Omega grad(phi0).grad(phi1) dA + C1 * int_Omega |grad phi1|^2 dA
                - 2 * int_Omega phi1 dA - 2 * A_hole = 0
    Por identidad de Green (phi0 = 0 en TODO el borde de Omega, tanto ext como hueco):
      int_Omega grad(phi0).grad(phi1) dA = -int_Omega phi0 * nabla^2(phi1) dA = 0 !!
    Por tanto:
      C1 = (2 * int_Omega phi1 dA + 2 * A_hole) / int_Omega |grad phi1|^2 dA
    Y J = 2 * int_Omega phi dA + 2 * C1 * A_hole = int_Omega |grad phi|^2 dA (por integracion por partes!).
    """
    ny, nx = inside_mask.shape
    idx = -np.ones((ny, nx), dtype=np.int32)
    pts = np.argwhere(inside_mask)
    n_unknown = len(pts)
    idx[inside_mask] = np.arange(n_unknown)

    rows, cols, vals = [], [], []
    rhs0 = np.full(n_unknown, 2.0 * h * h)
    rhs1 = np.zeros(n_unknown)

    # 5-point stencil: -nabla^2 u = (4 u_ij - sum u_nb) / h^2
    # Equation: 4 u_ij - sum u_nb = h^2 * f_ij
    i_arr = pts[:, 0]
    j_arr = pts[:, 1]
    u_arr = np.arange(n_unknown)

    rows.append(u_arr)
    cols.append(u_arr)
    vals.append(np.full(n_unknown, 4.0))

    for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        ni = i_arr + di
        nj = j_arr + dj
        in_bounds = (ni >= 0) & (ni < ny) & (nj >= 0) & (nj < nx)
        nb_idx = np.full(n_unknown, -1, dtype=np.int32)
        nb_idx[in_bounds] = idx[ni[in_bounds], nj[in_bounds]]

        # Interior neighbor
        m_int = nb_idx >= 0
        rows.append(u_arr[m_int])
        cols.append(nb_idx[m_int])
        vals.append(np.full(np.sum(m_int), -1.0))

        # Hole boundary neighbor -> phi1 = 1
        nb_hole = np.zeros(n_unknown, dtype=bool)
        nb_hole[in_bounds] = hole_mask[ni[in_bounds], nj[in_bounds]]
        rhs1[nb_hole] += 1.0

    A = sp.csr_matrix(
        (np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
        shape=(n_unknown, n_unknown),
    )

    lu = spla.splu(A.tocsc())
    u0 = lu.solve(rhs0)
    u1 = lu.solve(rhs1)

    phi0 = np.zeros((ny, nx))
    phi1 = np.zeros((ny, nx))
    phi0[inside_mask] = u0
    phi1[inside_mask] = u1
    phi1[hole_mask] = 1.0

    A_hole = np.sum(hole_mask) * h * h
    int_phi1 = np.sum(u1) * h * h

    # Discrete Dirichlet energy int |grad phi1|^2 dA = sum_edges (phi1_a - phi1_b)^2
    # Equivalently, from discrete Green's identity:
    # sum_{ij in Omega} u1 * (A u1) + sum_{edges Omega-Hole} (1 - u1)^2 ? Let's compute directly over all grid edges!
    # Any edge touching at least one interior node contributes (phi1_a - phi1_b)^2
    gx = phi1[:, 1:] - phi1[:, :-1]
    gy = phi1[1:, :] - phi1[:-1, :]
    # Mask edges that belong to Omega (at least one endpoint in inside_mask)
    ex_mask = inside_mask[:, 1:] | inside_mask[:, :-1]
    ey_mask = inside_mask[1:, :] | inside_mask[:-1, :]
    dirichlet_phi1 = np.sum(gx[ex_mask] ** 2) + np.sum(gy[ey_mask] ** 2)

    C1 = (2.0 * int_phi1 + 2.0 * A_hole) / dirichlet_phi1

    phi = phi0 + C1 * phi1
    J = 2.0 * np.sum(phi[inside_mask]) * h * h + 2.0 * C1 * A_hole

    # Also verify via Dirichlet energy of phi: J should equal int |grad phi|^2 dA
    gx_p = phi[:, 1:] - phi[:, :-1]
    gy_p = phi[1:, :] - phi[:-1, :]
    J_energy = np.sum(gx_p[ex_mask] ** 2) + np.sum(gy_p[ey_mask] ** 2)

    # Max shear gradient |grad phi| / h -> tau_max = (T/J) * |grad phi|_max -> Wt = J / |grad phi|_max
    grad_mag = np.zeros((ny, nx))
    # Use one-sided / central diffs at interior nodes
    dpx = (phi[1:-1, 2:] - phi[1:-1, :-2]) / (2.0 * h)
    dpy = (phi[2:, 1:-1] - phi[:-2, 1:-1]) / (2.0 * h)
    grad_mag[1:-1, 1:-1] = np.hypot(dpx, dpy)
    max_grad = np.max(grad_mag[inside_mask])
    Wt = J / max_grad

    return J, J_energy, C1, Wt, A_hole


def validate_annulus():
    Ro, Ri = 10.0, 2.1
    J_exact = 0.5 * math.pi * (Ro**4 - Ri**4)
    Wt_exact = J_exact / Ro
    for h in [0.1, 0.05]:
        xs = np.arange(-Ro - 2 * h, Ro + 2 * h, h)
        ys = np.arange(-Ro - 2 * h, Ro + 2 * h, h)
        X, Y = np.meshgrid(xs, ys)
        R = np.hypot(X, Y)
        hole = R < Ri
        inside = (R <= Ro) & (~hole)
        J, Je, C1, Wt, Ah = solve_prandtl_torsion(inside, hole, h)
        err = (J - J_exact) / J_exact * 100.0
        print(
            f"[Validacion anillo Ro={Ro}, Ri={Ri}, h={h}] "
            f"J_num={J:.1f} (J_en={Je:.1f}), J_exact={J_exact:.1f}, err={err:+.3f}%, "
            f"Wt_num={Wt:.1f} vs Wt_exact={Wt_exact:.1f}"
        )


if __name__ == "__main__":
    validate_annulus()
    print("-" * 72)

    loops = parse_step_section(STEP_PATH)
    outer_poly = None
    hole_polys = []
    for bt, poly in loops:
        A, cx, cy, Ix0, Iy0 = poly_props(poly)
        print(f"Loop {bt}: {len(poly)} pts, A={A:.4f} mm^2, centroid=({cx:.4f}, {cy:.4f})")
        if bt == "FACE_OUTER_BOUND":
            outer_poly = poly
        else:
            hole_polys.append(poly)

    A_out, cx_o, cy_o, Ix_o, Iy_o = poly_props(outer_poly)
    A_tot = A_out
    Sx = A_out * cx_o
    Sy = A_out * cy_o
    Ix0_tot = Ix_o
    Iy0_tot = Iy_o
    for hp in hole_polys:
        Ah, cxh, cyh, Ixh, Iyh = poly_props(hp)
        A_tot -= Ah
        Sx -= Ah * cxh
        Sy -= Ah * cyh
        Ix0_tot -= Ixh
        Iy0_tot -= Iyh

    cx = Sx / A_tot
    cy = Sy / A_tot
    Ix = Ix0_tot - A_tot * cy**2
    Iy = Iy0_tot - A_tot * cx**2

    # Center coordinates
    outer_c = outer_poly - np.array([cx, cy])
    holes_c = [hp - np.array([cx, cy]) for hp in hole_polys]
    xmax = np.max(np.abs(outer_c[:, 0]))
    ymax = np.max(np.abs(outer_c[:, 1]))
    Wx = Ix / ymax
    Wy = Iy / xmax
    print(f"\n=== Propiedades geometricas del STEP Alux 2020 V-slot ===")
    print(f"  Ancho x Alto = {2*xmax:.4f} x {2*ymax:.4f} mm")
    print(f"  A  = {A_tot:.2f} mm^2   (catalogo Alux: 162.10 mm^2)")
    print(f"  Ix = {Ix:.2f} mm^4   (catalogo Alux: 6531.00 mm^4)")
    print(f"  Iy = {Iy:.2f} mm^4   (catalogo Alux: 6531.00 mm^4)")
    print(f"  Wx = {Wx:.2f} mm^3   (catalogo Alux: 668.80 mm^3)")
    print(f"  Wy = {Wy:.2f} mm^3   (catalogo Alux: 668.80 mm^3)")
    r_hole_eq = math.sqrt((A_out - A_tot) / math.pi)
    print(f"  Agujero central: A_hole = {A_out - A_tot:.2f} mm^2 (D_eq = {2*r_hole_eq:.3f} mm)")

    # Solve Prandtl torsion on converging grids
    outer_path = Path(outer_c)
    hole_paths = [Path(hc) for hc in holes_c]

    J_res = []
    for h in [0.10, 0.05, 0.025]:
        xs = np.arange(-xmax - 2 * h, xmax + 2 * h, h)
        ys = np.arange(-ymax - 2 * h, ymax + 2 * h, h)
        X, Y = np.meshgrid(xs, ys)
        pts_grid = np.column_stack([X.ravel(), Y.ravel()])
        in_out = outer_path.contains_points(pts_grid).reshape(X.shape)
        in_hole = np.zeros_like(in_out)
        for hp in hole_paths:
            in_hole |= hp.contains_points(pts_grid).reshape(X.shape)
        inside = in_out & (~in_hole)
        A_grid = np.sum(inside) * h * h
        J, Je, C1, Wt, Ah_g = solve_prandtl_torsion(inside, in_hole, h)
        J_res.append((h, J, Wt, A_grid))
        print(
            f"  [h={h:.3f} mm] A_grid={A_grid:.2f} mm^2 | J={J:.1f} mm^4 (J_en={Je:.1f}) | "
            f"C1={C1:.3f} | Wt={Wt:.1f} mm^3"
        )

    # Richardson extrapolation from last two meshes (O(h) due to staircase boundary)
    h1, J1, Wt1, _ = J_res[-2]
    h2, J2, Wt2, _ = J_res[-1]
    J_rich = J2 + (J2 - J1) / (h1 / h2 - 1.0)
    print(f"\n  => J extrapolado (Richardson h->{0}): {J_rich:.1f} mm^4")
    print(f"  => J adoptado conservador (h=0.025 mm): {J2:.1f} mm^4 ({J2*1e-12:.4e} m^4)")
