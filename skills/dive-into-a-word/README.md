# 钻进一个字

![钻进一个字](../../previews/dive-into-a-word.webp)

镜头冲进屏幕上的一个字，穿过发光的小灯、线路和芯片，掉进一片数字海，退出来时数字又拼回这个字。20 秒，带音效，换成你想要的那个汉字。

## 照着做一条你自己的

把这段话粘给你的 AI，要用能在你电脑上跑命令的，比如 Claude Code、Codex：

```text
下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/dive-into-a-word/SKILL.md，照着帮我做一条「钻进一个字」的视频。
先问我要换成哪个字，再查我的电脑能不能跑，跑不了就告诉我走哪条路。
先出小样给我看，我点头了，你说清大概要多久，再渲整条，渲完自己检查好再给我。
我不懂技术，命令你来跑。要花钱、要登录、要重启，先问我。
```

它会先问你：换成哪个字。

## 想装上，以后常用

```bash
npx skills add Jun-Rex/rex-vfx -g --skill dive-into-a-word
```

装好后新开一个对话，说「用 dive-into-a-word 帮我做一条钻进一个字」。

做法在 [SKILL.md](SKILL.md)，源码在 [source](source)。要什么电脑、要多久、没有电脑怎么办，看[仓库首页](../../README.md#什么电脑能做)。
