# ちびっこポーズツール

[BOOTH](https://yunisaki.booth.pm/items/9255860) · [VPM](https://UnisakiStudio.github.io/ChibiPosing/) · [CHANGELOG](Packages/jp.unisakistudio.chibiposing/Documentation~/Localization/ja/CHANGELOG.md) · [VN3 (JA)](Packages/jp.unisakistudio.chibiposing/Legal/ChibiPosing_Terms_ja.pdf)

可愛い低身長アバターにぴったりのやんちゃで元気なちびっこ用姿勢をアバターに組み込めるツールです！
立ち・中腰・座り・うつ伏せ・仰向けの5種類から好きなポーズを選んで、普段のおしゃべりや写真撮影を楽しみましょう！

まめひなたを基準に調整した85ポーズを収録しています。
立ち23・中腰14・座り20・うつ伏せ11・仰向け17。ポーズの名前と見た目はUnityの「ポーズ一覧」で確認できます。

## アバターに追加する

1. Unityで、ちびっこポーズツールとゆにさきポーズシステムを導入したプロジェクトを開きます。
2. シーンのHierarchyで、使いたいHumanoidアバターの一番上のオブジェクトを右クリックします。
3. 「ゆにさきスタジオ」→「ちびっこポーズツール追加」を選びます。
4. アバターの直下に追加された「ちびっこポーズ」を選び、Inspectorで設定を確認します。
5. いつもどおりVRChat SDKからアバターをアップロードしてください。

Modular Avatarがビルド時に設定を組み込みます。取り外すときはアバターに追加した「ちびっこポーズ」を削除して、もう一度アップロードします。

## ゲーム内でポーズを選ぶ

Expressionsメニューの「ちびっこポーズ」を開き、使いたい分類からポーズを選びます。
VRでは頭を下げると、立ちから中腰、座りへと切り替わります。立ったときとしゃがんだときで違うポーズを選んでおくと、おしゃべりしながら自然に姿勢を変えられます。
デスクトップではCキーで中腰、Zキーで寝姿勢に切り替えられます。

## Unityでポーズやメニューを選ぶ

アバターの下にある「ちびっこポーズ」を選んでInspectorを開きます。

・「ポーズ一覧」では、名前で検索してSceneビューで姿勢をプレビューできます。よく使うポーズは同じ分類の先頭に移すと、ゲーム内の1ページ目から選べます。
・「機能」では、ゲーム内で使いたい機能を選べます。メニュー編集画面では一覧から好きな場所に機能をドラッグして配置できます。機能を追加したらInspectorでパラメーターの使用量も確認してください。
・「アバター調整」では、アバターの体格に合わせた補正を設定できます。まめひなた用の基準データを同梱しています。

## ゲーム内で使える機能

・寝返り　仰向けで「すやすや」「おひるね」「ひざたて」を選ぶと、頭の傾きに合わせて横向きになれます。
・撮影モード　ポーズを取ったアバターから離れて、自分の目線とは違う角度からカメラを構えられます。
・左右反転　選んだ姿勢を左右反対にできます。
・足の高さ／床の高さ　足側の高さを整えたいときは「足の高さ」、頭を含めて身体全体を上下に動かしたいときは「床の高さ」を使います。
・呼吸　姿勢ごとに呼吸の強さを設定できます。ゲーム内でオン・オフしたいときは呼吸のメニューも追加してください。

## 手足の位置を調整する

「ポーズ一覧」で直したいポーズの「アニメーション調整」を開き、Sceneビューを見ながら関節の角度や身体の高さを調整して保存します。
座りや寝姿勢は横からも見てみてください。手のひらやお尻が床から浮いていないか、足が床に埋まっていないかを確認できます。
ポーズやメニューの設定を変更したら、アバターを再アップロードしてください。

## 変更履歴・お問い合わせ

使用中のバージョンと変更履歴は「ちびっこポーズ」のInspector上部で確認できます。
お問い合わせ　https://help.unisakistudio.jp/

## 利用規約

Legalフォルダの「ChibiPosing_Terms_ja.pdf」が日本語の利用規約です。英語・韓国語・中国語の参考訳も同梱しています。

ゆにさきスタジオ

[ja](README.md) · [en](README.en.md) · [fr](README.fr.md) · [it](README.it.md) · [zh-Hans](README.zh-Hans.md) · [zh-Hant](README.zh-Hant.md) · [ko](README.ko.md) · [th](README.th.md) · [de](README.de.md) · [es](README.es.md) · [pt](README.pt.md) · [pt-BR](README.pt-BR.md) · [ru](README.ru.md) · [uk](README.uk.md) · [pl](README.pl.md) · [nl](README.nl.md) · [sv](README.sv.md) · [da](README.da.md) · [fi](README.fi.md) · [nb](README.nb.md) · [cs](README.cs.md) · [tr](README.tr.md) · [id](README.id.md) · [vi](README.vi.md) · [hi](README.hi.md) · [bn](README.bn.md) · [ta](README.ta.md) · [te](README.te.md) · [ar](README.ar.md) · [he](README.he.md)
