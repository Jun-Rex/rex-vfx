# 塑料凳大迁徙

![塑料凳大迁徙](../../previews/plastic-stool-migration.webp)

照着动物纪录片拍一大群红色塑料凳：迁徙、过河、被办公转椅追、叠成柱子。40 秒，带声音，旁白自己写自己录，没录之前先用电脑念的垫着。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/plastic-stool-migration/SKILL.md，照着帮我做一条「塑料凳大迁徙」的视频。
旁白我要用自己写的话、自己的声音。先问我每一段想说什么，没主意就看着画面帮我写几版让我挑，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：十句旁白说什么，最后那一嗓子喊什么，自己录还是先用电脑念的。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill plastic-stool-migration
```

装好后新开一个对话，说「用 plastic-stool-migration 帮我做一条塑料凳大迁徙」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
