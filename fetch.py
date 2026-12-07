    return None

data = fetch_data()

if data is None:
    print("取得処理が未設定です")
    raise SystemExit(0)

if not isinstance(data, dict):
    raise ValueError("データ形式が不正です")

if not isinstance(data.get("days"), dict):
    raise ValueError("daysの形式が不正です")

Path("source.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("データ保存完了")
