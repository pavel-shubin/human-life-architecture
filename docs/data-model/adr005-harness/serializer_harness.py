#!/usr/bin/env python3
"""Reproducible isolated ADR-005 A/B/C serializer comparison harness.
No database, production schema, external service, or real user content is used.
"""
from __future__ import annotations
import argparse, base64, copy, hashlib, json, re, sys, time
from pathlib import Path
import yaml
import mistune
import bleach

ROOT = Path(__file__).parent
FIX = ROOT / "fixtures"
PARSER = mistune.create_markdown(renderer="ast")


def sha(b: bytes) -> str: return hashlib.sha256(b).hexdigest()

def load_fixture(path: Path):
    raw = path.read_bytes()
    if path.suffix == ".md":
        text = raw.decode("utf-8")
        m = re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", text, re.S)
        if not m: raise ValueError(f"{path.name}: missing YAML front matter")
        metadata = yaml.safe_load(m.group(1)) or {}
        body = m.group(2)
        model = {"fixture_id": metadata["fixture_id"], "kind": "article", "format": "markdown", "metadata": metadata, "body": body, "ast": PARSER(body)}
        if metadata["fixture_id"] == "F-04":
            original = (FIX / metadata["source_original"]).read_bytes()
            model["source_original"] = {"name": metadata["source_original"], "bytes": original, "sha256": sha(original)}
        return model
    if path.suffix == ".html":
        return {"fixture_id": "F-06", "kind": "raw_external_source", "format": "html", "metadata": {"ingest_state": "quarantined", "editorial_accepted": False}, "body_bytes": raw}
    if path.suffix == ".json":
        data = json.loads(raw)
        return {"fixture_id": data["fixture_id"], "kind": "non_article_boundary", "format": "json", "metadata": {}, "structured": data}
    raise ValueError(path)


def jsonable(x):
    if isinstance(x, bytes): return {"$bytes": base64.b64encode(x).decode("ascii")}
    if isinstance(x, dict): return {k: jsonable(v) for k,v in x.items() if k != "ast"}
    if isinstance(x, list): return [jsonable(v) for v in x]
    return x

def unjsonable(x):
    if isinstance(x, dict) and set(x) == {"$bytes"}: return base64.b64decode(x["$bytes"])
    if isinstance(x, dict): return {k: unjsonable(v) for k,v in x.items()}
    if isinstance(x, list): return [unjsonable(v) for v in x]
    return x

def semantic(model):
    """Recompute AST from preserved Markdown; AST is derived, not authority."""
    m = copy.deepcopy(model)
    if m.get("format") == "markdown": m["ast"] = PARSER(m["body"])
    return m

# A: actual Markdown document with constrained YAML front matter; non-Markdown sources use opaque base64 envelope.
def encode_a(m):
    payload={"format_version":1,"fixture_id":m["fixture_id"],"kind":m["kind"],"format":m["format"],"metadata":m.get("metadata",{})}
    if m.get("format")=="markdown":
        payload["body_encoding"]="markdown-body"
        if "source_original" in m:
            payload["source_original"]={"name":m["source_original"]["name"],"sha256":m["source_original"]["sha256"],"bytes_b64":base64.b64encode(m["source_original"]["bytes"]).decode()}
        front=yaml.safe_dump(payload,allow_unicode=True,{ort_keys=True}).rstrip()
        return ("---\n"+font+"\n---\n"+m["body"]).encode("utf-8")
    payload["body_encoding"]="base64-opaque"
    if "body_bytes" in m: payload["body_b64"]=base64.b64encode(m["body_bytes"]).decode()
    if "structured" in m: payload["structured"]=m["structured"]
    return yaml.safe_dump(payload,allow_unicode=True,sort_keys=True).encode("utf-8")
def decode_a(b):
    text=b.decode("utf-8")
    m=re.match(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z",text,re.S)
    if m:
        p=yaml.safe_load(m.group(1))
        if p.get("format_version")!=1 or p.get("body_encoding")!="markdown-body": raise ValueError("unsupported A envelope")
        model={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":"markdown","metadata":p["metadata"],"body":m.group(2)}
        if "source_original" in p:
            so=p["source_original"]; model["source_original"]={"name":so["name"],"sha256":so["sha256"],"bytes":base64.b64decode(so["bytes_b64"])}
        return semantic(model)
    p=yaml.safe_load(text)
    if p.get("format_version")!=1 or p.get("body_encoding")!="base64-opaque": raise ValueError("unsupported A opaque envelope")
    model={"fixture_id":p["fixture_id"],"kind":p["kind"],"format":p["format"],"metadata":p["metadata"]}
    if "body_b64" in p: model["body_bytes"]=base64.b64decode(p["body_b64"])
    if "structured" in p: model["structured"]=p["structured"]
    return semantic(model)

# B: typed JSON block tree; markdown is represented as an ordered tree and exact source leaf.
def encode_b(m):
    obj=jsonable(m)
    if m.get("format")=="markdown":
        obj["block_tree"]={"type":"document","children":m["ast"],"source_markdown":m["body"]}
    return json.dumps({"format":"B","version":1,"document":obj}, ensure_ascii=False, sort_keys=True, separators=(",",":" )).encode()
def decode_b(b):
    o=json.loads(b)
    if o.get("format")!="B" or o.get("version")!=1: raise ValueError("unsupported B envelope")
    m=unjsonable(o["document"])
    if m.get("format")=="markdown":
        tree=m.pop("block_tree")
        if tree["source_markdown"] != m["body"]: raise ValueError("B source/tree mismatch")
        if tree["children"] != PARSER(m["body"]): raise ValueError("B tree/source mismatch")
    return semantic(m)

# C: hybrid envelope: metadata + typed AST + constrained Markdown prose + immutable source references.
def encode_c(m):
    obj=jsonable(m)
    if m.get("format")=="markdown":
        obj["content"]={"kind":"hybrid_markdown_tree","version":1,"blocks":m["ast"],"markdown_leaf":m["body"]}
    elif m.get("format")=="html":
        obj["content"]={"kind":"opaque_native_source","media_type":"text/html","bytes":base64.b64encode(m["body_bytes"]).decode()}
    return json.dumps({"format":"C","version":1,"envelope":obj}, ensure_ascii=False, sort_keys=True, separators=(",",":" )).encode()
def decode_c(b):
    o=json.loads(b)
    if o.get("format")!="C" or o.gev™\œÚ[ÛˆŠHOLNˆ˜Z\ÙH˜[YQ\œ›ÜŠ[œİ\ÜYÈ[™[ÜHŠBˆO][šœÛÛ˜X›JÖÈ™[™[ÜH—JBˆYˆK™Ù]
™›Ü›X]ŠOOH›X\šÙİÛˆ‚ˆÏ[KœÜ
˜ÛÛ[ŠBˆYˆÖÈ›X\šÙİÛ—ÛXYˆ—HOHVÈ˜›ÙH—HÜˆÖÈ˜›ØÚÜÈ—HOHT”ÑTŠVÈ˜›ÙH—JNˆ˜Z\ÙH˜[YQ\œ›ÜŠÈ™YKÜÛİ\˜ÙHZ\ÛX]ÚŠBˆ[YˆK™Ù]
™›Ü›X]ŠOOHš[‚ˆÏ[KœÜ
˜ÛÛ[ŠBˆYˆ˜\ÙM˜XÛÙJÖÈ˜]\È—JHOHVÈ˜›ÙWØ]\È—Nˆ˜Z\ÙH˜[YQ\œ›ÜŠÈ˜]]™HÛİ\˜ÙHZ\ÛX]ÚŠBˆ™]\›ˆÙ[X[XÊJB‚”ÑT’PSV‘T”Ï^ÈHŠ[˜ÛÙWØKXÛÙWØJKˆŠ[˜ÛÙWØ‹XÛÙWØŠKÈŠ[˜ÛÙWØËXÛÙWØÊ_B‚™Yˆ[Š
N‚ˆš[\ÏVÑ’VÈ‘‹L‹›Y‹’VÈ‘‹LË›Y‹’VÈ‘‹L›Y‹’VÈ‘‹LKšœÛÛˆ‹’VÈ‘‹L‹š[—Bˆ[Ù[ÏVÛØYÙš^\™J
H›Üˆ[ˆš[\×Bˆ™\İ[ÏV×NÈ˜Z[\™\ÏV×NÈ\ÜÙ\[ÛœÏLˆ›Üˆ[Ù[[ˆ[Ù[Î‚ˆ^XİY\Ù[X[XÊ[Ù[
Bˆ›Üˆ˜[YK
[˜ËXÊH[ˆÑT’PSV‘T”Ëš][\Ê
N‚ˆ][YKœ\™—ØÛİ[\Š
NÈ[˜ÛÙYY[˜Ê[Ù[
NÈXÛÙYYXÊ[˜ÛÙY
NÈ[\ÙYJ[YKœ\™—ØÛİ[\Š
K]
JŒLˆ\]X[JXÛÙYOY^XİY
Bˆ\ÜÙ\[ÛœÊÏLBˆ™\İ[Ë˜\[™
È™š^\™H›[Ù[È™š^\™WÚY—K˜Ø[™Y]H›˜[YKœ›İ[™İš\ˆ”TÔÈˆYˆ\]X[[ÙH‘RS‹š[œ]ÜÚLMˆœÚJœÛÛ‹™[\ÊœÛÛ˜X›J[Ù[
K[œİ\™WØ\ØÚZOQ˜[ÙKÛÜÚÙ^\ÏUYJK™[˜ÛÙJ
JK›İ]]ÜÚLMˆœÚJ[˜ÛÙY
K˜]\È›[Š[˜ÛÙY
K™[\ÙYÛ\Èİ[™
[\ÙYÊ_JBˆYˆ›İ\]X[ˆ˜Z[\™\Ë˜\[™
ˆÛ[Ù[ÉÙš^\™WÚY	×_HÛ˜[Y_HÙ[X[XÈ›İ[™]š\Z\ÛX]ÚŠBˆÈ]\›Z[š\İXÈ[˜ÛÙ[™Âˆ\ÜÙ\[ÛœÊÏLBˆYˆ[˜Ê[Ù[
HOY[˜ÛÙYˆ˜Z[\™\Ë˜\[™
ˆÛ[Ù[ÉÙš^\™WÚY	×_HÛ˜[Y_H›Û‹Y]\›Z[š\İXÈÙ\šX[^˜][ÛˆŠBˆÈX\šÙİÛˆ[šÜÈ[™™\İY\İ\˜YÜ˜\\™H™\Ù\™Y[ˆ‹L‹Ñ‹LÈ[™\İY^XÚ]K‚ˆYˆ[Ù[™Ù]
™›Ü›X]ŠOOH›X\šÙİÛˆ‚ˆ\İTT”ÑTŠXÛÙYÈ˜›ÙH—JBˆYˆ[Ù[È™š^\™WÚY—H[ˆ
‘‹LÈ‹‘‹LŠN‚ˆ\×Û[šÏX[J‹™Ù]
\HŠOOH›[šÈˆ›Üˆˆ[ˆØ[Ê\İ
JBˆ\ÜÙ\[ÛœÊÏLBˆYˆ›İ\×Û[šÎˆ˜Z[\™\Ë˜\[™
ˆÛ[Ù[ÉÙš^\™WÚY	×_HÛ˜[Y_HX\šÙİÛˆ[šÈ™\Ù\˜][Ûˆ˜Z[YŠBˆYˆ[Ù[È™š^\™WÚY—HOH‘‹Lˆ‚ˆ\ÜÙ\[ÛœÊÏLBˆYˆ–Ğ]]ÜYÛİÚŞ_4&ô-t,ˆ4$´bô,ô/´`´`t.´.4.WHˆ›İ[ˆXÛÙYÈ˜›ÙH—Nˆ˜Z[\™\Ë˜\[™
ˆÛ[Ù[ÉÙš^\™WÚY	×_HÛ˜[Y_H]]ÜˆX\šÙ\ˆ™\Ù\˜][Ûˆ˜Z[YŠBˆÈ˜]]™HÛİ\˜ÙH]HY[]H›Üˆ‹LÜšYÚ[˜[[™‹Lˆ˜]Èš[K‚ˆYˆ[Ù[È™š^\™WÚY—OOH‘‹L‚ˆ\ÜÙ\[ÛœÊÏLBˆYˆ[Ù[ÈœÛİ\˜ÙWÛÜšYÚ[˜[—VÈ˜]\È—HOH
’VÈ‘‹L[˜]]™KZ[[ÜšYÚ[˜[š[ŠKœ™XYØ]\Ê
Nˆ˜Z[\™\Ë˜\[™
‘‹LÛİ\˜ÙHÜšYÚ[˜[]HZ\ÛX]ÚŠBˆYˆ[Ù[È™š^\™WÚY—OOH‘‹Lˆ‚ˆ\ÜÙ\[ÛœÊÏLBˆYˆ‰Ù]KZ[™Ù\İ\İ]OHœ]X\˜[[™Y‰È›İ[ˆ[Ù[È˜›ÙWØ]\È—Nˆ˜Z[\™\Ë˜\[™
‘‹Lˆ]X\˜[[™HX\šÙ\ˆZ\ÜÚ[™ÈŠBˆÈ‹LKÑ‹LˆÛXŞH›İ[™\šY\Îˆ™Z]\ˆ\ÈHØ[›ÛšXØ[\XÛH™\]Z\š[™ÈX\šÙİÛˆÛİ\˜ÙK‚ˆŒO[™^
H›ÜˆH[ˆ[Ù[ÈYˆVÈ™š^\™WÚY—OOH‘‹LHŠNÈŒ[™^
H›ÜˆH[ˆ[Ù[ÈYˆVÈ™š^\™WÚY—OOH‘‹LˆŠBˆ\ÜÙ\[ÛœÊÏL‚ˆYˆŒVÈšÚ[™—HOH››Û—Ø\XÛWØ›İ[™\HˆÜˆŒ–È›Y]Y]H—K™Ù]
™Y]ÜšX[ØXØÙ\YŠH\È›İ˜[ÙNˆ˜Z[\™\Ë˜\[™
œÛXŞH›İ[™\HÛ\ÜÚYšXØ][Ûˆ˜Z[YŠBˆÈ‹L‹Ñ‹LËÑ‹LXØÙ\Y\XÛHØÛÜK‚ˆ›ÜˆšY[ˆ
‘‹Lˆ‹‘‹LÈ‹‘‹LŠN‚ˆO[™^
›Üˆ[ˆ[Ù[ÈYˆÈ™š^\™WÚY—OOYšY
NÈ\ÜÙ\[ÛœÊÏLBˆYˆVÈ›Y]Y]H—K™Ù]
˜Ø[›ÛšXØ[ÙY]ÜšX[ØÛÜœ\ÈŠH\È›İYNˆ˜Z[\™\Ë˜\[™
ˆÙšYH\XÛHØÛÜHZ\ÜÚ[™ÈŠBˆÈØY™H™[™\š[™ÈÚXÚÎˆ›XXÚ™[[İ™\ÈØÜš\[™˜]˜\ØÜš\T“È™Z™Xİ[šÛ›İÛˆ[œØY™HØÚ[YK‚ˆÜİ[OIÏœØY™OÜØÜš\˜[\
JOÜØÜš\H™YHš˜]˜\ØÜš\˜[\
JH˜˜YØO‰ÂˆÛX[X›XXÚ˜ÛX[ŠÜİ[KYÜÏ^Èœ‹˜HŸK]šX]\Ï^È˜H–Èš™Yˆ—_K›İØÛÛÏ^Èš‹šÈ‹›XZ[ÈŸKİš\UYJBˆ\ÜÙ\[ÛœÊÏL‚ˆYˆœØÜš\ˆ[ˆÛX[‹›İÙ\Š
HÜˆš˜]˜\ØÜš\ˆˆ[ˆÛX[‹›İÙ\Š
Nˆ˜Z[\™\Ë˜\[™
œØY™H™[™\š[™È˜Z[YŠBˆÈX[›Ü›YY”ÓÓˆ]\İ˜Z[È[šÛ›İÛˆ™\œÚ[ÛœÈ]\İ˜Z[ÛÜÙY‚ˆ\ÜÙ\[ÛœÊÏL‚ˆNˆœÛÛ‹›ØYÊ‰ŞÈ˜œ›ÚÙ[ˆ‰ÊHÈ˜Z[\™\Ë˜\[™
›X[›Ü›YY”ÓÓˆXØÙ\YŠBˆ^Ù\œÛÛ‹’”ÓÓ‘XÛÙQ\œ›Üˆ\ÜÂˆNˆXÛÙWØJ‰ŞÈ™›Ü›X]ˆH‹™\œÚ[ÛˆNNKœ^[ØYß_IÊNÈ˜Z[\™\Ë˜\[™
[šÛ›İÛˆ™\œÚ[ÛˆXØÙ\YŠBˆ^Ù\˜[YQ\œ›Üˆ\ÜÂˆÈ\ÛÛ]YZYÜ˜][Ûˆ[[Ûœİ˜][ÛˆŒKOŒˆ™\Ù\™\ÈY[]H[™ÛÛ[‚ˆŒO^È™\œÚ[ÛˆŒK˜\XÛWÚYˆ•TÕSRQËLH‹˜›ÙHˆ›ZYÜ˜][Ûˆš^\™HŸBˆŒ^È™\œÚ[ÛˆŒ‹šY[]HÈ˜\XÛWÚYŒVÈ˜\XÛWÚY—_K˜ÛÛ[È›X\šÙİÛˆŒVÈ˜›ÙH—__Bˆ\ÜÙ\[ÛœÊÏLBˆYˆŒ–ÈšY[]H—VÈ˜\XÛWÚY—HO]ŒVÈ˜\XÛWÚY—HÜˆŒ–È˜ÛÛ[—VÈ›X\šÙİÛˆ—HO]ŒVÈ˜›ÙH—Nˆ˜Z[\™\Ë˜\[™
œŞ[]XÈZYÜ˜][Ûˆ˜Z[YŠBˆÈ™\Üˆ™\Ü^Èœ[ˆˆ”ËPQŒKPÓÔ”TËLˆ‹œ]ÛˆœŞ\Ë™\œÚ[Û‹œÜ]

VÌKœ^X[[X[[—×İ™\œÚ[Û—×Ë›Z\İ[™H[Z\İ[™K—×İ™\œÚ[Û—×Ë˜›XXÚ˜›XXÚ—×İ™\œÚ[Û—×Ë™š^\™\È–ÛVÈ™š^\™WÚY—H›ÜˆH[ˆ[Ù[×K˜\ÜÙ\[ÛœÈ˜\ÜÙ\[ÛœË™˜Z[\™\È™˜Z[\™\Ëœ™\İ[Èœ™\İ[Ëœİ]\Èˆ”TÔÈˆYˆ›İ˜Z[\™\È[ÙH‘RSŸBˆİ]ZœÛÛ‹™[\Ê™\Ü[œİ\™WØ\ØÚZOQ˜[ÙK[™[L‹ÛÜÚÙ^\ÏUYJBˆ
“ÓÕÈœ[‹\™\İ[ËšœÛÛˆŠKÜš]Wİ^
İ]
È—ˆ‹[˜ÛÙ[™ÏH]‹NŠBˆš[
İ]
Bˆ™]\›ˆYˆ›İ˜Z[\™\È[ÙHB‚™YˆØ[Ê›Ù\ÊN‚ˆ›Üˆˆ[ˆ›Ù\Î‚ˆZY[‚ˆYˆ\Ú[œİ[˜ÙJ‹Xİ
N‚ˆ›Üˆˆ[ˆ‹˜[Y\Ê
N‚ˆYˆ\Ú[œİ[˜ÙJŠK\İ
NˆZY[œ›ÛHØ[ÊŠBˆ[Yˆ\Ú[œİ[˜ÙJ‹Xİ
NˆZY[œ›ÛHØ[Êİ—JB‚šYˆ×Û˜[YW×ÏOH—×ÛXZ[—×È‚ˆ\X\™Ü\œÙK\™İ[Y[\œÙ\Š
NÈ\œ\œÙWØ\™ÜÊ
NÈ˜Z\ÙHŞ\İ[Q^]
[Š
JB