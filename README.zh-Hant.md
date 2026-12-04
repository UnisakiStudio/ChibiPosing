# 小不點姿勢工具

[BOOTH](https://yunisaki.booth.pm/items/9255860) · [VPM](https://UnisakiStudio.github.io/ChibiPosing/) · [CHANGELOG](Packages/jp.unisakistudio.chibiposing/Documentation~/Localization/zh-Hant/CHANGELOG.md) · [VN3 (JA)](Packages/jp.unisakistudio.chibiposing/Legal/ChibiPosing_Terms_ja.pdf)

給小個子化身添上一組俏皮又有活力的兒童姿勢吧！
為五類姿勢選好動作後，化身會隨頭部高度和朝向自動切換，聊天和拍照時都能用上。

收錄了以 Mamehinata（まめひなた）為基準調整的 85 個姿勢。
站姿 23 / 半蹲姿勢 14 / 坐姿 20 / 俯臥 11 / 仰臥 17
可以在 Unity 的姿勢清單中查看名稱並預覽動作。

## 新增到化身

1. 在 Unity 中開啟已安裝小不點姿勢工具和 Unisaki 姿勢系統的專案。
2. 在場景的 Hierarchy 中右鍵單擊要使用的 Humanoid 化身的根物件。
3. 在右鍵選單中依次選擇以下專案。　ゆにさきスタジオ → ちびっこポーズツール追加
4. 選中新增在化身正下方的姿勢工具，在 Inspector 中檢查設定。 (ちびっこポーズ)
5. 照常透過 VRChat SDK 上傳化身。

Modular Avatar 會在構建時應用設定。要移除工具，刪除化身下新增的姿勢工具物件，再重新上傳化身即可。

## 在 VRChat 中選擇姿勢

開啟 Expressions 選單中的小不點姿勢，從想用的分類裡選擇動作。 (小不點姿勢)
在 VR 中降低頭部高度，化身會從站立切換到半蹲，再切換到坐姿。分別選好站立和半蹲時的動作，就能在聊天時自然地變換姿勢。
在桌面模式中按 C 鍵半蹲，按 Z 鍵切換到臥姿。

## 在 Unity 中設定姿勢和選單

選中化身下的姿勢工具，開啟 Inspector。 (ちびっこポーズ)

姿勢 — 在姿勢列表中按名稱搜尋，即可在 Scene 檢視中預覽動作。把常用姿勢移到同一分類的最前面，就能在遊戲選單的第一頁選到。
功能 — 選擇要在遊戲中使用的功能。在選單編輯畫面中，將功能從列表拖到所需的位置。新增功能後，請在 Inspector 中檢查引數用量。
虛擬化身設定 — 在化身調整中可以根據化身的體型設定姿勢修正。工具內含 Mamehinata 的基準資料。

## 遊戲內功能

拍照模式 — 開啟拍攝模式後，可以離開已擺好姿勢的化身，從與自己視線不同的角度舉起相機。
左右鏡像 — 左右翻轉可以映象顯示當前姿勢。
要調整腳部一側的高度，請使用腳部高度；要上下移動包括頭部在內的整個身體，請使用地面高度。
呼吸 — 可以按姿勢設定呼吸強度。如果想在遊戲內開關呼吸，請同時新增呼吸選單項。

## 調整手腳的位置

在姿勢列表中開啟要修改的姿勢的動畫調整視窗。對照 Scene 檢視調整關節角度和身體高度，然後儲存。
坐姿和臥姿也可以從側面檢視，檢查手掌或臀部有沒有懸空，以及腳有沒有陷進地面。
更改姿勢或選單設定後，請重新上傳化身。

## 更新記錄與諮詢

在姿勢工具的 Inspector 頂部可以檢視正在使用的版本及更新記錄。
聯絡我們　https://help.unisakistudio.jp/

## 使用條款

日文使用條款見以下檔案，另附英文、韓文和中文參考譯本。　Legal/ChibiPosing_Terms_ja.pdf

Unisaki Studio

[ja](README.md) · [en](README.en.md) · [fr](README.fr.md) · [it](README.it.md) · [zh-Hans](README.zh-Hans.md) · [zh-Hant](README.zh-Hant.md) · [ko](README.ko.md) · [th](README.th.md) · [de](README.de.md) · [es](README.es.md) · [pt](README.pt.md) · [pt-BR](README.pt-BR.md) · [ru](README.ru.md) · [uk](README.uk.md) · [pl](README.pl.md) · [nl](README.nl.md) · [sv](README.sv.md) · [da](README.da.md) · [fi](README.fi.md) · [nb](README.nb.md) · [cs](README.cs.md) · [tr](README.tr.md) · [id](README.id.md) · [vi](README.vi.md) · [hi](README.hi.md) · [bn](README.bn.md) · [ta](README.ta.md) · [te](README.te.md) · [ar](README.ar.md) · [he](README.he.md)
