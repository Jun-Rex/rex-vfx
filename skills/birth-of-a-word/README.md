# 一个字的诞生

![一个字的诞生](../../previews/birth-of-a-word.webp)

一句问话冲进屏幕，十五万个小家伙里最胆小的那个被选中，和同伴手拉手连成一句回答。40 秒，带声音，问话和回答都能换，要用中文。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/birth-of-a-word/SKILL.md，照着帮我做一条「一个字的诞生」的视频。
先问我屏幕上打什么问话、AI 回什么话，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：屏幕上打什么问话，AI 回哪两句短话。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill birth-of-a-word
```

装好后新开一个对话，说「用 birth-of-a-word 帮我做一条一个字的诞生」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
