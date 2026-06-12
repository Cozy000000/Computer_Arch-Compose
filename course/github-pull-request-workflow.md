# GitHub Pull Request Workflow

这份手册记录本课程仓库创建真实 Pull Request 的标准流程。每个 PR 应包含一项独立、
有价值且可审查的改动；不要为了成就创建空 PR。

## 1. 从最新 Main 创建分支

```bash
git switch main
git pull --ff-only origin main
git switch -c docs/descriptive-branch-name
```

## 2. 检查并提交改动

```bash
git status --short
git diff
git add path/to/changed-file
git commit -m "docs: describe the useful change"
```

## 3. 推送分支

```bash
git push -u origin docs/descriptive-branch-name
```

GitHub 会输出一个创建 PR 的网页链接。打开链接，确认：

```text
base: main
compare: docs/descriptive-branch-name
```

填写 PR 标题、改动摘要和验证方式，然后创建 PR。

## 4. 合并并同步

在 GitHub 审查改动后点击 `Squash and merge`。随后同步本地：

```bash
git switch main
git pull --ff-only origin main
git status --short --branch
```

## Optional: GitHub CLI

安装并登录 `gh` 后，可以使用：

```bash
gh pr create \
  --base main \
  --head docs/descriptive-branch-name \
  --title "docs: describe the useful change" \
  --body "Summary and verification"

gh pr merge --squash --delete-branch
```

## Pull Shark

Pull Shark 由成功合并的 PR 触发。个人仓库中的真实 PR 可以计入，但 GitHub 徽章可能
不会立即刷新。持续让学习日志、实验报告、测试改进和教材纠错分别通过正常 PR 合并。

