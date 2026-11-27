"""将已登记素材分到镜头表或待核表，并可校验同结构的人工或模型输出。"""
import argparse
import csv
import json
import sys
from pathlib import Path

FIELDS = ["编号", "顺序", "画面", "时长秒", "来源记录", "使用状态"]


def load_plan(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("表头及次序应为 " + "、".join(FIELDS))
        rows = []
        seen = set()
        for line, raw in enumerate(reader, 2):
            if None in raw or any(value is None for value in raw.values()):
                raise ValueError(f"第 {line} 行的列数与表头不一致")
            item = {field: value.strip() for field, value in raw.items()}
            key = item["编号"]
            if not key or key in seen:
                raise ValueError(f"第 {line} 行的编号缺失或重复")
            if not item["画面"]:
                raise ValueError(f"第 {line} 行缺少画面说明")
            seen.add(key)
            for field in ("顺序", "时长秒"):
                try:
                    item[field] = int(item[field])
                except ValueError:
                    raise ValueError(f"第 {line} 行的{field}应为正整数") from None
                if item[field] <= 0:
                    raise ValueError(f"第 {line} 行的{field}应为正整数")
            rows.append(item)
    ready, hold = [], []
    for item in sorted(rows, key=lambda item: (item["顺序"], item["编号"])):
        reasons = []
        if not item["来源记录"]:
            reasons.append("缺来源")
        if item["使用状态"] != "本次可用":
            reasons.append("使用范围待确认")
        if reasons:
            hold.append({"编号": item["编号"], "原因": reasons})
        else:
            ready.append({field: item[field] for field in ("编号", "画面", "时长秒", "来源记录")})
    return {"镜头表": ready, "待核表": hold, "可用总秒数": sum(row["时长秒"] for row in ready)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", metavar="候选结果.json", type=Path)
    mode.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        plan = load_plan(args.csv)
        if args.check:
            candidate = json.loads(args.check.read_text(encoding="utf-8-sig"))
            # 比较序列化后的数据，区分 true 与 1 等 JSON 类型，同时忽略对象键的书写顺序。
            if json.dumps(candidate, sort_keys=True) != json.dumps(plan, sort_keys=True):
                raise ValueError("结果与输入规则不符。检查镜头顺序、来源、待核原因与时长；用 --summary 查看参考结果")
            print("通过：镜头顺序、来源、待核原因和可用总时长均与清单一致。")
        elif args.summary:
            for row in plan["镜头表"]:
                print(f'可用  {row["编号"]}  {row["时长秒"]} 秒  {row["画面"]}')
            for row in plan["待核表"]:
                print(f'待核  {row["编号"]}  {"、".join(row["原因"])}')
            print(f'共 {len(plan["镜头表"])} 条可用，{plan["可用总秒数"]} 秒；{len(plan["待核表"])} 条待核。')
        else:
            print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, csv.Error) as error:
        print(f"未通过：{error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
