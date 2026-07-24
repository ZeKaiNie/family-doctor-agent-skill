#!/usr/bin/env bash
set -euo pipefail

# 从仓库根目录运行；也可以把 diff 文件路径作为第一个参数传入。
DIFF_FILE="${1:-family-doctor-skill-final.diff}"

if [[ ! -f "$DIFF_FILE" ]]; then
  echo "错误：找不到 diff 文件：$DIFF_FILE" >&2
  echo "请将 family-doctor-skill-final.diff 放在仓库根目录，或传入文件路径。" >&2
  exit 1
fi

if ! git rev-parse --show-toplevel >/dev/null 2>&1; then
  echo "错误：当前目录不是 Git 仓库。" >&2
  exit 1
fi

echo "切换并更新 master..."
git checkout master
git pull

echo "创建发布分支..."
git checkout -b refactor/method-protocol-layer

echo "应用 diff..."
git apply --whitespace=nowarn --ignore-whitespace --ignore-space-change "$DIFF_FILE"

echo "提交改动..."
git add -A
git commit -m "重构为方法/协议层：现查现证+本地档案+开窗即读+自审协议+多agent兼容"

echo "推送发布分支..."
git push -u origin refactor/method-protocol-layer

echo "完成。"
