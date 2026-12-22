"""Build a launcher release with a classic scope fallback and pinned motion bank."""
import argparse, hashlib, json, shutil, tempfile, zipfile
from pathlib import Path
import generate_index as gen

ROOT = Path(__file__).resolve().parents[1]
REPO = "jojokengly/NVForever-CodeMods"
INDEX = "codemods-index.json"

def build(args):
    tag = args.tag
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp)
        classic, current = stage/"classic", stage/"current"
        gen.generate(ROOT/"classic", classic, REPO, tag, args.timestamp, fnvtool=args.fnvtool)
        gen.generate(ROOT, current, REPO, tag, args.timestamp, fnvtool=args.fnvtool, previous=args.previous)
        catalog = json.loads((current/INDEX).read_bytes())
        scope = next(m for m in catalog["mods"] if m["id"] == "dual-render-scope")
        old = json.loads((classic/INDEX).read_bytes())["mods"][0]
        del old["id"]
        if not any(v["version"] == old["version"] for v in scope.get("previous_versions", [])):
            scope.setdefault("previous_versions", []).append(old)
            for p in classic.glob("*.zip"):
                shutil.copyfile(p, current/p.name)
        motion = json.loads((ROOT/"motion-source.json").read_bytes())["mods"][0]
        gen.expect(hashlib.sha256(args.motion.read_bytes()).hexdigest() == motion["sha256"], "Motion ZIP hash mismatch")
        key = motion["download_url"].split("/")[-1]
        motion.update(tag=tag, download_url=f"https://github.com/{REPO}/releases/download/{tag}/{key}")
        if args.fnvtool:
            import subprocess
            with zipfile.ZipFile(args.motion) as z:
                z.extractall(stage/"motion")
            subprocess.run([str(args.fnvtool),"codemod","check",str(stage/"motion"),"--game-files"],check=True)
        shutil.copyfile(args.motion, current/key)
        catalog["mods"].append(motion)
        gen.validate_catalog(catalog, REPO)
        (current/INDEX).write_text(json.dumps(catalog, indent=2)+"\n",encoding="utf-8",newline="\n")
        sums = []
        for entry in catalog["mods"]:
            for v in [entry,*entry.get("previous_versions",[])]:
                if v["tag"] != tag:
                    continue
                p = current/v["download_url"].split("/")[-1]
                digest = hashlib.sha256(p.read_bytes()).hexdigest()
                gen.expect(digest == v["sha256"] and p.stat().st_size == v["size_bytes"], "Asset mismatch")
                with zipfile.ZipFile(p) as z:
                    gen.expect(z.testzip() is None and "codemod.toml" in z.namelist(), "Invalid package")
                sums.append(f"{digest}  {p.name}\n")
        (current/"SHA256SUMS.txt").write_text("".join(sorted(sums)),encoding="ascii",newline="\n")
        shutil.copytree(current,args.output)
        print(len(catalog["mods"]), "mods,",len(sums),"packages")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--tag",required=True)
    p.add_argument("--timestamp",type=int,required=True)
    for arg in ["motion","output","previous","fnvtool"]:
        p.add_argument("--"+arg,type=Path,required=arg in ("motion","output"))
    build(p.parse_args())
