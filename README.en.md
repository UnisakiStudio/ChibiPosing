# Chibi Posing Tool

[BOOTH](https://yunisaki.booth.pm/items/9255860) · [VPM](https://UnisakiStudio.github.io/ChibiPosing/) · [CHANGELOG](Packages/jp.unisakistudio.chibiposing/Documentation~/Localization/en/CHANGELOG.md) · [VN3 (JA)](Packages/jp.unisakistudio.chibiposing/Legal/ChibiPosing_Terms_ja.pdf)

Give your small avatar playful, energetic poses made for little characters!
Choose poses for five categories that switch automatically with the height and angle of your head, whether you're chatting with friends or taking photos.

Includes 85 poses adjusted using Mamehinata as the reference avatar.
Standing 23 / Crouching 14 / Sitting 20 / Prone 11 / Supine 17
See pose names and previews in Unity's pose list.

## Add the tool to your avatar

1. Open the Unity project where you installed Chibi Posing Tool and the Unisaki Posing System.
2. In the scene Hierarchy, right-click the root object of the Humanoid avatar you want to use.
3. Choose the following command from the context menu.　ゆにさきスタジオ → ちびっこポーズツール追加
4. Select the pose tool directly under the avatar and check its settings in the Inspector. (ちびっこポーズ)
5. Upload the avatar with the VRChat SDK as usual.

Modular Avatar applies the settings during the build. To remove the tool, delete the pose tool object you added under the avatar and upload the avatar again.

## Choose a pose in VRChat

Open the Chibi Poses submenu in the Expressions menu, choose a category and select a pose. (Chibi Poses)
In VR, lowering your head switches from standing to crouching and then sitting. Choose a different pose for standing and crouching so you can change posture naturally while chatting.
On desktop, press C to crouch or Z to lie down.

## Choose poses and menu items in Unity

Select the pose tool under the avatar and open its Inspector. (ちびっこポーズ)

Poses — In the pose list, search by name and preview a pose in the Scene view. Move a favourite pose to the top of its category to put it on the first page in VRChat.
Features — Select the features you want to use in VRChat. In the menu editor, drag a feature from the list to the desired slot. After adding features, check parameter usage in the Inspector.
Avatar Setup — Use avatar adjustments to match poses to your avatar's build. Reference data for Mamehinata is included.

## Features you can use in VRChat

Photo Mode — Photography mode lets you step away from your posed avatar and aim the camera from a different angle.
Mirror — Mirroring flips the selected pose from left to right.
Use foot height to adjust the feet. Use floor height to move the entire body up or down, including the head.
Breathing — Set the strength of breathing for each posture. Add the breathing menu control if you want to switch it on and off in VRChat.

## Adjust the position of hands and feet

Open the animation adjustment window for a pose in the pose list. Adjust the joint angles and body height while watching the Scene view, then save.
Check sitting and lying poses from the side as well. Look for palms or hips floating above the floor, or feet sinking into it.
After changing poses or menu settings, upload the avatar again.

## Version history and support

The current version and release notes appear at the top of the pose tool's Inspector.
Contact support　https://help.unisakistudio.jp/

## Terms of use

The Japanese terms of use are in the following file. English, Korean and Chinese reference translations are also included.　Legal/ChibiPosing_Terms_ja.pdf

Unisaki Studio

[ja](README.md) · [en](README.en.md) · [fr](README.fr.md) · [it](README.it.md) · [zh-Hans](README.zh-Hans.md) · [zh-Hant](README.zh-Hant.md) · [ko](README.ko.md) · [th](README.th.md) · [de](README.de.md) · [es](README.es.md) · [pt](README.pt.md) · [pt-BR](README.pt-BR.md) · [ru](README.ru.md) · [uk](README.uk.md) · [pl](README.pl.md) · [nl](README.nl.md) · [sv](README.sv.md) · [da](README.da.md) · [fi](README.fi.md) · [nb](README.nb.md) · [cs](README.cs.md) · [tr](README.tr.md) · [id](README.id.md) · [vi](README.vi.md) · [hi](README.hi.md) · [bn](README.bn.md) · [ta](README.ta.md) · [te](README.te.md) · [ar](README.ar.md) · [he](README.he.md)
