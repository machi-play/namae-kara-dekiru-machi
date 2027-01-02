# Safari / iPhone 対策（見た目は変えない）
- スクリプト: /home/user/proposals/safari/fix_safari.py（--check／--part 部分名,…／--variant 0|1／-o 出力。main には書かない）
- 確認ページ（非公開）: https://claude.ai/artifact/Xv8THmJmU2NDRoHyHHSBqN（#v0 現在／#v1 修正後。「状況」で古い iPhone の状態を再現）
## 優先順
1. dark（高）: iOS 16.4〜17.4 で light-dark() が無く、押したボタン・カードの地・線・題字の赤が消える。@supports の代わりで同じ色を出す。
2. zoom（高）: 誕生月の欄が14pxで、iPhoneはタップで拡大したまま。iPhone/iPadだけ maximum-scale=1（ピンチ拡大は可）。
3. im（中）: iOS 16.3以前・WebGL無しで「つくっています」が終わらない → お知らせを表示。
4. vram（中）: 冬の夜 165→101MB、たくさん作った後 約210→67〜139MB。画質は同じ。
5. ctx（低〜中）: タブを裏に回したあと冬の町の雪が崩れる → 描き直し。
6. old（低）: iOS 13以前でオープニングが覆ったまま → 外してお知らせ。
## 最低バージョン: 動く13.1、3D 16.4、色が正しい17.5（dark込みで16.4）、完全一致18（canvas filter 未対応、未修正）。
## 証明: 49町の絵・ページ8枚とも差0ピクセル、160町エラー0、WebGL喪失→復帰で差0。
## 折り返し: step3 で iPad 縦（701〜720px）でまだ数px はみ出す → step3 側で対応中。
