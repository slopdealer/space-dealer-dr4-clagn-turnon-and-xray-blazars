#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-042 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as042.py",
        "tables/gold12_clagn_turnon_and_xray_blazars.csv",
        "tables/as042_30_nonmq_three_survey_agn.csv",
        "tables/as042_highz_150_zqsoc_audit.csv",
        "tables/as042_turnon_asymmetry_stats.csv",
        "figures/fig1_erass1_turnon_asymmetry_and_zqsoc_audit.png",
        "figures/fig2_joint_gaia_ztf_neowise_reverberation_gallery.png",
        "figures/gold12_agn_blazar_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution 300-DPI non-empty PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_erass1_turnon_asymmetry_and_zqsoc_audit.png",
        "figures/fig2_joint_gaia_ztf_neowise_reverberation_gallery.png",
        "figures/gold12_agn_blazar_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 4500 or h < 2000 or sz < 800_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Complete 150-source z_qsoc accuracy audit + gmag_qsoc absolute-mag trap + 0 registry overlap
    t150 = read_csv("tables/as042_highz_150_zqsoc_audit.csv")
    u150 = len({int(r["source_id"]) for r in t150})
    n_mq = sum(1 for r in t150 if bval(r["has_mq"]))
    n_bz = sum(1 for r in t150 if bval(r["has_bzcat"]))
    n_vsx = sum(1 for r in t150 if bval(r["has_vsx"]))
    n_reg150 = sum(1 for r in t150 if bval(r["in_published_registry_156"]))
    mq_z_rows = [r for r in t150 if bval(r["has_mq"]) and not math.isnan(fval(r["mq_z"])) and not math.isnan(fval(r["redshift_qsoc"]))]
    n_ok_all = sum(1 for r in mq_z_rows if abs(fval(r["redshift_qsoc"]) - fval(r["mq_z"])) <= 0.5)
    hz_rows = [r for r in mq_z_rows if fval(r["redshift_qsoc"]) >= 2.5]
    n_ok_hz = sum(1 for r in hz_rows if abs(fval(r["redshift_qsoc"]) - fval(r["mq_z"])) <= 0.5)
    n_stellar = sum(1 for r in t150 if r["z3_verdict"] == "STELLAR_IMPOSTOR_TRAP")
    max_gmag_qsoc = max(fval(r["gmag_qsoc"]) for r in t150)
    ok_150 = (
        len(t150) == 150 and u150 == 150 and n_mq == 105 and n_bz == 1 and n_vsx == 0 and n_reg150 == 0
        and len(mq_z_rows) == 104 and n_ok_all == 101 and len(hz_rows) == 71 and n_ok_hz == 70
        and n_stellar == 1 and max_gmag_qsoc < -19.0
    )
    check(
        "04_zqsoc_150_audit_and_schema_trap",
        ok_150,
        f"N=150 (MQ={n_mq}, BZCAT={n_bz}, VSX={n_vsx}, reg_ov={n_reg150}); z_qsoc={n_ok_all}/{len(mq_z_rows)} ({100*n_ok_all/len(mq_z_rows):.2f}%), z>=2.5={n_ok_hz}/{len(hz_rows)}, stellar={n_stellar}, max(gmag_qsoc)={max_gmag_qsoc:.2f}",
        results,
    )

    # 05. Complete 30-source 3-survey non-Milliquas AGN catalog invariants
    t30 = read_csv("tables/as042_30_nonmq_three_survey_agn.csv")
    u30 = len({int(r["source_id"]) for r in t30})
    n_gaia30 = sum(1 for r in t30 if int(r["gaia_n_ep"]) >= 50 and fval(r["gaia_span_yr"]) >= 4.9)
    n_nw30 = sum(1 for r in t30 if int(r["nw_n_visits"]) >= 14 and fval(r["nw_w1_amp"]) >= 0.45)
    n_bwb30 = sum(1 for r in t30 if fval(r["gaia_bwb_delta_bprp"]) < 0.0)
    n_ztf30 = sum(1 for r in t30 if int(r["ztf_n_clean"]) > 0)
    tot_ztf30 = sum(int(r["ztf_n_clean"]) for r in t30)
    max_abbe = max(fval(r["gaia_abbe"]) for r in t30)
    n_mq_bz_30 = sum(1 for r in t30 if bval(r["in_milliquas"]) or bval(r["in_bzcat"]) or bval(r["in_vsx"]) or bval(r["in_published_registry_156"]))
    check(
        "05_three_survey_30_catalog",
        len(t30) == 30 and u30 == 30 and n_gaia30 == 30 and n_nw30 == 29 and n_bwb30 == 28 and n_ztf30 == 20 and tot_ztf30 >= 18900 and max_abbe < 0.09 and n_mq_bz_30 == 0,
        f"rows=30, Gaia66m={n_gaia30}/30, NW10yr={n_nw30}/30, BWB={n_bwb30}/30, ZTF={n_ztf30}/30 ({tot_ztf30} ep), max_abbe={max_abbe:.4f}, MQ/BZ/VSX/Reg={n_mq_bz_30}",
        results,
    )

    # 06. Exact 85.0% (17/20) Turn-On Asymmetry & exact binomial p-values
    st = {r["cohort_id"]: r for r in read_csv("tables/as042_turnon_asymmetry_stats.csv")}
    s_cl = st.get("CLAGN_ALL_20_TURNON")
    s_west = st.get("CLAGN_ERASS1_WEST_16_TURNON")
    s_er70 = st.get("WEST_HEM_ERASS1_EX70")
    s_bwb = st.get("ALL_30_BLUER_WHEN_BRIGHTER")
    asym_ok = (
        len(st) == 14
        and s_cl is not None and int(s_cl["k_success"]) == 17 and int(s_cl["n_total"]) == 20 and abs(fval(s_cl["pct_success"]) - 85.0) < 0.01 and fval(s_cl["binom_p_two_sided"]) < 0.003
        and s_west is not None and int(s_west["k_success"]) == 13 and int(s_west["n_total"]) == 16 and fval(s_west["binom_p_two_sided"]) < 0.025
        and s_er70 is not None and int(s_er70["k_success"]) == 37 and int(s_er70["n_total"]) == 38
        and s_bwb is not None and int(s_bwb["k_success"]) == 28 and int(s_bwb["n_total"]) == 30
    )
    check(
        "06_turnon_asymmetry_binomial_stats",
        asym_ok,
        f"CL-AGN Turn-On=17/20 (85.0%, p={s_cl['binom_p_two_sided']}); eRASS1 West=13/16 (81.25%, p={s_west['binom_p_two_sided']}); EX70 West eRASS1=37/38 (97.37%)",
        results,
    )

    # 07. Strict Radio-Quiet (26/30) vs Radio-Loud Blazar (4/30) separation across NVSS+FIRST+SUMSS
    n_rq30 = sum(1 for r in t30 if not bval(r["has_radio_any_20as"]))
    n_rad30 = sum(1 for r in t30 if bval(r["has_radio_any_20as"]))
    rad_ids = {int(r["source_id"]) for r in t30 if bval(r["has_radio_any_20as"])}
    exp_rad = {2883831365422878592, 3907304067554900480, 1261338195829432576, 4605069608427219968}
    check(
        "07_radio_quiet_vs_blazar_split",
        n_rq30 == 26 and n_rad30 == 4 and rad_ids == exp_rad,
        f"Strictly RQ (0 NVSS/FIRST/SUMSS within 20\")={n_rq30}/30; Radio Blazars={n_rad30}/30",
        results,
    )

    # 08. Reverberation lag dichotomy: 25/25 RQ CL-AGNs parsec-scale dust torus vs zero-lag BL Lac jet
    rq_nw = [r for r in t30 if (not bval(r["has_radio_any_20as"])) and int(r["nw_n_visits"]) >= 14]
    min_rmax_rq = min(fval(r["iccf_rmax"]) for r in rq_nw)
    min_tau_rq = min(fval(r["tau_rest_d"]) for r in rq_nw)
    max_tau_rq = max(fval(r["tau_rest_d"]) for r in rq_nw)
    by30 = {int(r["source_id"]): r for r in t30}
    bl_jet = by30.get(3907304067554900480)
    jet_tau = fval(bl_jet["tau_rest_d"]) if bl_jet else float("nan")
    jet_rmax = fval(bl_jet["iccf_rmax"]) if bl_jet else float("nan")
    check(
        "08_reverberation_lag_torus_vs_jet",
        len(rq_nw) == 25 and min_rmax_rq >= 0.87 and min_tau_rq >= 80.0 and max_tau_rq <= 350.0 and jet_rmax >= 0.94 and jet_tau < 25.0,
        f"25/25 RQ CL-AGNs r_max>={min_rmax_rq:.3f}, tau_rest={min_tau_rq:.1f}-{max_tau_rq:.1f} d vs BL Lac RX J1223 tau_rest={jet_tau:.1f} d (r={jet_rmax:.3f})",
        results,
    )

    # 09. Headline Track A Turn-Ons (#1 DR4 678958600634951424 & #2 Bright G=17.62 DR4 3480585627744747008)
    gold = read_csv("tables/gold12_clagn_turnon_and_xray_blazars.csv")
    by_g = {int(r["source_id"]): r for r in gold}
    g1 = by_g.get(678958600634951424)
    g2 = by_g.get(3480585627744747008)
    to_ok = (
        g1 is not None and g2 is not None
        and fval(g1["gaia_g_net_change"]) < -1.55 and fval(g1["nw_w1_net_change"]) < -0.65 and int(g1["ztf_n_clean"]) >= 1300 and fval(g1["iccf_rmax"]) > 0.98 and int(g1["n_nb_3arcsec"]) == 0
        and fval(g2["phot_g_mean_mag"]) < 17.65 and fval(g2["erass_flux_cgs"]) > 2.0e-12 and fval(g2["gaia_g_amp"]) > 1.90 and int(g2["ztf_n_clean"]) >= 100 and fval(g2["tau_rest_d"]) > 200.0
    )
    check(
        "09_headline_clagn_turnons",
        to_ok,
        f"678958...424: netG={g1['gaia_g_net_change']}, ZTF={g1['ztf_n_clean']}, r={g1['iccf_rmax']}; 348058...008: G={g2['phot_g_mean_mag']}, eRASS={g2['erass_flux_cgs']}, tau_r={g2['tau_rest_d']}d" if (g1 and g2) else "missing",
        results,
    )

    # 10. Headline Track A Turn-Offs (#3 DR4 4937805599632291456 & #4 11-yr Full-Cycle DR4 4219289117550744064)
    g3 = by_g.get(4937805599632291456)
    g4 = by_g.get(4219289117550744064)
    tf_ok = (
        g3 is not None and g4 is not None
        and fval(g3["gaia_g_net_change"]) > 1.35 and fval(g3["nw_w1_amp"]) > 1.30 and fval(g3["erass_flux_cgs"]) > 5.0e-14 and fval(g3["tau_rest_d"]) > 250.0
        and fval(g4["gaia_g_amp"]) > 2.10 and fval(g4["nw_w1_net_change"]) > 0.90 and int(g4["ztf_n_clean"]) >= 1300 and 150.0 < fval(g4["tau_rest_d"]) < 200.0
    )
    check(
        "10_headline_clagn_turnoffs",
        tf_ok,
        f"493780...456: netG=+{g3['gaia_g_net_change']}, dW1={g3['nw_w1_amp']}, tau_r={g3['tau_rest_d']}d; 421928...064: dG={g4['gaia_g_amp']}, netW1=+{g4['nw_w1_net_change']}, tau_r={g4['tau_rest_d']}d" if (g3 and g4) else "missing",
        results,
    )

    # 11. Headline Track B Radio+X-Ray Blazars (#9 RX J1223, #10 NVSS+SUMSS 288383...592) & Bright High-z QSOs (#11, #12)
    g9 = by_g.get(3907304067554900480)
    g10 = by_g.get(2883831365422878592)
    g11 = by_g.get(2584470667420779392)
    g12 = by_g.get(1097272133045271296)
    tb_ok = (
        all(x is not None for x in (g9, g10, g11, g12))
        and fval(g9["erass_flux_cgs"]) > 8.0e-12 and fval(g9["first_flux_mjy"]) > 1.2 and fval(g9["nw_w1_amp"]) > 1.50 and int(g9["ztf_n_clean"]) >= 1400
        and fval(g10["nvss_flux_mjy"]) > 45.0 and fval(g10["sumss_flux_mjy"]) > 50.0 and fval(g10["erass_flux_cgs"]) > 3.5e-13 and fval(g10["radio_loudness_r"]) > 300.0
        and fval(g11["phot_g_mean_mag"]) < 16.80 and fval(g11["redshift_qsoc"]) > 2.80 and int(g11["ztf_n_clean"]) >= 1300
        and fval(g12["phot_g_mean_mag"]) < 17.40 and fval(g12["redshift_qsoc"]) > 3.10 and int(g12["ztf_n_clean"]) >= 2200
    )
    check(
        "11_track_b_blazars_and_highz_qsos",
        tb_ok,
        f"RXJ1223 eRASS={g9['erass_flux_cgs']} dW1={g9['nw_w1_amp']}; 288383 NVSS={g10['nvss_flux_mjy']}/SUMSS={g10['sumss_flux_mjy']}mJy; 258447 G={g11['phot_g_mean_mag']} z={g11['redshift_qsoc']}; 109727 G={g12['phot_g_mean_mag']} z={g12['redshift_qsoc']}",
        results,
    )

    # 12. Gold 12 Sky Atlas schema, uniqueness, 8+4 track balance, 0 MQ/BZCAT/VSX/Registry/OpenAlex/arXiv
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary", "cutout_pixel_std"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_ta = sum(1 for r in gold if r["track"] == "Track_A_RQ_CLAGN")
    n_tb = sum(1 for r in gold if r["track"] == "Track_B_Blazar_HighZ")
    n_lit = sum(int(r["openalex_hits"]) + int(r["arxiv_hits"]) for r in gold)
    n_bad_cat = sum(1 for r in gold if bval(r["in_milliquas"]) or bval(r["in_bzcat"]) or bval(r["in_vsx"]) or bval(r["in_published_registry_156"]))
    n_br5 = sum(int(r["n_brighter_5arcsec"]) for r in gold)
    check(
        "12_gold12_schema_novelty_and_balance",
        len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_ta == 8 and n_tb == 4 and n_lit == 0 and n_bad_cat == 0 and n_br5 == 0,
        f"rows={len(gold)} (TrackA={n_ta}, TrackB={n_tb}), Sky Atlas OK, MQ/BZ/VSX/Reg={n_bad_cat}, OpenAlex+arXiv={n_lit}, brighter_5\"={n_br5}",
        results,
    )

    # 13. Gold 12 non-blank LS-DR10 optical cutouts (min pixel_std >= 18.0 >> 8.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    n_ls10 = sum(1 for r in gold if r["cutout_survey"] == "LS-DR10")
    check(
        "13_gold12_cutouts_nonblank",
        min_std >= 18.0 and n_ls10 == 12,
        f"12/12 non-blank 30x30 arcsec LS-DR10 cutouts (min pixel_std={min_std:.2f} >> 8.0 gate)",
        results,
    )

    # 14. Metadata files (.zenodo.json & CITATION.cff) valid and properly attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-042" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-042 / MIT", results)

    # 15. Strict LF line endings across all text files in publication pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero forbidden tokens / em-dashes / hardware or internal codename leaks
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as042.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
