# 小不点姿势工具

[BOOTH](https://yunisaki.booth.pm/items/9255860) · [VPM](https://UnisakiStudio.github.io/ChibiPosing/) · [CHANGELOG](Packages/jp.unisakistudio.chibiposing/Documentation~/Localization/zh-Hans/CHANGELOG.md) · [VN3 (JA)](Packages/jp.unisakistudio.chibiposing/Legal/ChibiPosing_Terms_ja.pdf)

给小个子化身添上一组俏皮又有活力的儿童姿势吧！
为五类姿势选好动作后，化身会随头部高度和朝向自动切换，聊天和拍照时都能用上。

收录了以 Mamehinata（まめひなた）为基准调整的 85 个姿势。
站姿 23 / 半蹲姿势 14 / 坐姿 20 / 俯卧 11 / 仰卧 17
可在 Unity 的姿势列表里查看名称并预览动作。

## 添加到化身

1. 在 Unity 中打开已安装小不点姿势工具和 Unisaki 姿势系统的项目。
2. 在场景的 Hierarchy 中右键单击要使用的 Humanoid 化身的根对象。
3. 在右键菜单中依次选择以下项目。　ゆにさきスタジオ → ちびっこポーズツール追加
4. 选中添加在化身正下方的姿势工具，在 Inspector 中检查设置。 (ちびっこポーズ)
5. 照常通过 VRChat SDK 上传化身。

Modular Avatar 会在构建时应用设置。要移除工具，删除化身下添加的姿势工具对象，再重新上传化身即可。

## 在 VRChat 中选择姿势

打开 Expressions 菜单中的小不点姿势，从想用的分类里选择动作。 (小不点姿势)
在 VR 中降低头部高度，化身会从站立切换到半蹲，再切换到坐姿。分别选好站立和半蹲时的动作，就能在聊天时自然地变换姿势。
在桌面模式中按 C 键半蹲，按 Z 键切换到卧姿。

## 在 Unity 中设置姿势和菜单

选中化身下的姿势工具，打开 Inspector。 (ちびっこポーズ)

姿势 — 在姿势列表中按名称搜索，即可在 Scene 视图中预览动作。把常用姿势移到同一分类的最前面，就能在游戏菜单的第一页选到。
功能 — 选择要在游戏中使用的功能。在菜单编辑画面中，将功能从列表拖到所需的位置。添加功能后，请在 Inspector 中检查参数用量。
头像设置 — 在化身调整中可以根据化身的体型设置姿势修正。工具内含 Mamehinata 的基准数据。

## 游戏内功能

拍照模式 — 开启拍摄模式后，可以离开已摆好姿势的化身，从与自己视线不同的角度举起相机。
左右镜像 — 左右翻转可以镜像显示当前姿势。
要调整脚部一侧的高度，请使用脚部高度；要上下移动包括头部在内的整个身体，请使用地面高度。
呼吸 — 可以按姿势设置呼吸强度。如果想在游戏内开关呼吸，请同时添加呼吸菜单项。

## 调整手脚的位置

在姿势列表中打开要修改的姿势的动画调整窗口。对照 Scene 视图调整关节角度和身体高度，然后保存。
坐姿和卧姿也可以从侧面查看，检查手掌或臀部有没有悬空，以及脚有没有陷进地面。
更改姿势或菜单设置后，请重新上传化身。

## 更新记录与咨询

在姿势工具的 Inspector 顶部可以查看正在使用的版本及更新记录。
联系我们　https://help.unisakistudio.jp/

## 使用条款

日文使用条款见以下文件，另附英文、韩文和中文参考译本。　Legal/ChibiPosing_Terms_ja.pdf

Unisaki Studio

[ja](README.md) · [en](README.en.md) · [fr](README.fr.md) · [it](README.it.md) · [zh-Hans](README.zh-Hans.md) · [zh-Hant](README.zh-Hant.md) · [ko](README.ko.md) · [th](README.th.md) · [de](README.de.md) · [es](README.es.md) · [pt](README.pt.md) · [pt-BR](README.pt-BR.md) · [ru](README.ru.md) · [uk](README.uk.md) · [pl](README.pl.md) · [nl](README.nl.md) · [sv](README.sv.md) · [da](README.da.md) · [fi](README.fi.md) · [nb](README.nb.md) · [cs](README.cs.md) · [tr](README.tr.md) · [id](README.id.md) · [vi](README.vi.md) · [hi](README.hi.md) · [bn](README.bn.md) · [ta](README.ta.md) · [te](README.te.md) · [ar](README.ar.md) · [he](README.he.md)
