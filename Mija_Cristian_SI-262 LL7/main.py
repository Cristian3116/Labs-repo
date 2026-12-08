from httptools import PATHS, report


def main():
    rezultate = []
    for path in PATHS:
        info = report(path)
        info["path"] = path
        rezultate.append(info)

    reusite = [r for r in rezultate if r.get("status") == 200]
    esuate = len(rezultate) - len(reusite)

    reusite_sortate = sorted(reusite, key=lambda r: r["seconds"], reverse=True)

    for r in reusite_sortate:
        print(f"{r['path']} -> {r['status']}, {r['seconds']} secunde")

    print(f"Reușite: {len(reusite)} | Eșuate: {esuate}")


if __name__ == "__main__":
    main()