#!/usr/bin/env python3
"""ヘルプの最初の原稿(日本語・英語)を、haseth-api に入れる形の JSON にする。

使い方: python3 docs/make-help.py > docs/audioshift-help.json
原稿はこのファイルの HELP。公開したあとは CMS「アプリのヘルプ」で直す(ここを直しても本番は変わらない)。
"""
import json

# (カテゴリの slug, アイコン(SF Symbols の名前), {言語: 名前}, [(記事の slug, {言語: (題名, 本文)})])
HELP = [
    ("basics", "waveform", {"ja": "はじめに", "en": "Getting Started"}, [
        ("choosing-audio", {
            "ja": ("音声を選択する", "最初の画面の「音声を選択」から、変換したい音声を選択します。一度に何件でも選択できます。\n\n- **ファイルから選択**: ファイル App から選択します。iCloud Drive や、外付けストレージにある音声も選択できます。\n- **フォルダから選択**: フォルダを選択すると、その中（中のフォルダも含む）の音声ファイルをまとめてリストに追加します。フォルダの中の動画は追加しません。\n- **写真の動画から選択**: 写真ライブラリの動画を選択し、その音声を取り出します。\n\n選択したあとも、右上の ＋ から音声を追加できます。リストの行を左にスワイプすると、その音声をリストから削除できます（元のファイルは削除されません）。\n\nほかのアプリの「共有」から「Audio Shift」を選択して、音声を渡すこともできます。"),
            "en": ("Choosing audio", "Tap **Choose Audio** on the first screen and pick the audio you want to convert. You can pick as many files as you like.\n\n- **Choose Files**: pick from the Files app. Audio on iCloud Drive or an external drive works too.\n- **Choose a Folder**: pick a folder and every audio file inside it (including subfolders) is added to the list. Videos in the folder are not added.\n- **Choose a Video from Photos**: pick a video from your photo library, and its audio is taken out.\n\nYou can add more with the + button at the top right. Swipe a row to the left to remove that file from the list (the original file is not deleted).\n\nYou can also send audio to Audio Shift from the share sheet in other apps."),
        }),
        ("converting", {
            "ja": ("変換する", "1. 音声を選択します。\n2. 上の「変換後の形式」をタップして、形式を選択します。迷ったら、おすすめの **MP3** のままで構いません。\n3. 「保存先」を選択します。\n4. 下の「まとめて変換」をタップします。\n\n音声は上から順に、1件ずつ変換されます。途中でやめるときは「キャンセル」をタップします。それまでに変換が完了した音声は保存されます。\n\n開始前に、変換後のおおよそのサイズが下に表示されます。空き容量が不足しそうなときは、開始前にお知らせします。"),
            "en": ("Converting", "1. Choose your audio.\n2. Tap **Convert To** at the top and pick a format. When in doubt, leave it on the recommended **MP3**.\n3. Choose where to save under **Save To**.\n4. Tap **Convert All** at the bottom.\n\nFiles are converted one at a time, from the top. To stop partway, tap **Cancel**. Files already converted are kept.\n\nBefore you start, the approximate size after converting is shown at the bottom. If free space looks too low, you are warned before starting."),
        }),
        ("where-saved", {
            "ja": ("保存先を選択する・変換した音声を探す", "保存先は2つから選択できます。\n\n- **フォルダ**: 選択したフォルダに保存します。iCloud Drive や外付けストレージも選択できます。\n- **アプリ内**: このアプリの中に保存します。ファイル App の「このiPhone内」>「Audio Shift」からも確認できます。\n\n写真 App には保存しません。\n\n選択した保存先は、次回以降も使用されます。同じ名前のファイルがあるときは、上書きせず「名前 2」のように番号を付けて保存します。\n\n## 変換した音声を探す\n\n変換が完了した画面の「保存先を開く」で、保存したフォルダをアプリの中で開いて、そのまま再生・共有できます。あとから探すときは、最初の画面の右上の時計のボタンから **履歴** を開いてください。"),
            "en": ("Choosing where to save, and finding converted files", "There are two places to save.\n\n- **Folder**: saves to a folder you choose, including iCloud Drive or an external drive.\n- **In This App**: saves inside the app. You can also see these in the Files app under On My iPhone > Audio Shift.\n\nNothing is saved to the Photos app.\n\nYour choice is remembered for next time. If a file with the same name exists, it is never overwritten; a number is added, like “Name 2”.\n\n## Finding converted files\n\nOn the finished screen, tap **Open Folder** to open the save location inside the app, where you can play and share the files. To find them later, open **History** from the clock button at the top right of the first screen."),
        }),
        ("from-video", {
            "ja": ("動画から音声を取り出す", "動画を選択すると、その音声だけを取り出して、選択した形式の音声ファイルにします。MP4・MOV・MKV・AVI・WMV・FLV・WebM などの動画に対応しています。\n\n- **ファイル App の動画**: 「ファイルから選択」で動画を選択します。\n- **写真 App の動画**: 「写真の動画から選択」で選択します。\n- **ほかのアプリの動画**: そのアプリの「共有」から「Audio Shift」を選択します。\n\n「フォルダから選択」では、フォルダの中の音声ファイルだけを追加します。動画は追加しません。\n\n動画から音声を取り出す場合、元の動画は常に残ります。「ゴミ箱に移動」を選択していても、動画は移動しません。\n\n音声が含まれていない動画は変換できません。"),
            "en": ("Taking the audio from a video", "Choose a video and only its audio is taken out and made into an audio file in the format you pick. Videos such as MP4, MOV, MKV, AVI, WMV, FLV, and WebM are supported.\n\n- **Videos in the Files app**: pick the video with **Choose Files**.\n- **Videos in the Photos app**: pick it with **Choose a Video from Photos**.\n- **Videos in other apps**: choose Audio Shift from that app’s share sheet.\n\n**Choose a Folder** adds only the audio files in the folder. Videos are not added.\n\nWhen audio is taken from a video, the original video is always kept. Even with **Move to Trash** chosen, the video is not moved.\n\nA video with no sound can’t be converted."),
        }),
    ]),
    ("formats", "arrow.triangle.2.circlepath", {"ja": "形式と音質", "en": "Formats and Quality"}, [
        ("which-format", {
            "ja": ("どの形式を選択すればよいか", "## 圧縮（サイズを小さくする形式）\n\n- **MP3**: ほとんどの機器やアプリで再生できます。迷ったらこの形式がおすすめです。\n- **M4A（AAC）**: iPhone や Mac に適した形式です。MP3 より小さいサイズで同等の音質になります。\n- **Opus**: 小さいサイズでも高音質です。通話の録音や配信に向いています。\n- **OGG（Vorbis）**: ゲームや Android、Web サイトでの利用に向いています。\n- **WMA**: 旧型の Windows ソフトやプレーヤー向けです。\n- **AC3**: DVD やホームシアター機器向けです。5.1ch に対応しています。\n\n## ロスレス・非圧縮（音質を落とさない形式）\n\n- **FLAC**: 音質を落とさずに保存します。WAV の半分ほどのサイズになります。\n- **M4A（Apple Lossless）**: 音質を落とさずに保存します。ミュージック App で再生できます。\n- **WAV**: 非圧縮です。編集ソフトや古い機器向けで、サイズは大きくなります。\n- **AIFF**: 非圧縮です。Mac の音楽制作ソフト向けで、サイズは大きくなります。\n\n圧縮された音声（MP3 など）をロスレスの形式に変換しても、音質は元より良くなりません。"),
            "en": ("Which format to choose", "## Compressed (smaller files)\n\n- **MP3**: plays on almost any device or app. Choose this when in doubt.\n- **M4A (AAC)**: ideal for iPhone and Mac. The same quality as MP3 in a smaller file.\n- **Opus**: good quality even in small files. Suited to voice recordings and streaming.\n- **OGG (Vorbis)**: for games, Android, and websites.\n- **WMA**: for older Windows software and players.\n- **AC3**: for DVDs and home theater gear. Keeps 5.1 surround.\n\n## Lossless and uncompressed (no quality loss)\n\n- **FLAC**: lossless, at about half the size of WAV.\n- **M4A (Apple Lossless)**: lossless. Plays in the Music app.\n- **WAV**: uncompressed. For editing software and older gear. Files are large.\n- **AIFF**: uncompressed. For music software on Mac. Files are large.\n\nConverting compressed audio (such as MP3) to a lossless format does not make it sound better than the original."),
        }),
        ("lossless", {
            "ja": ("「無劣化で変換」とは", "音声や動画のファイルは、音声のデータを「入れ物」に入れたものです。中の音声が変換後の形式でもそのまま使えるときは、再エンコードせず、入れ物だけを替えます。たとえば、AAC の音声が入った MP4 の動画を M4A にするときや、MP3 を MP3 にするときです。\n\nこのとき、リストの音声に **無劣化で変換** と表示されます。音質は元のままで、変換は短時間で完了します。\n\n再エンコードが必要なときは、音声の長さに応じて時間がかかります。\n\n## 正しく再生できないとき\n\n無劣化で変換した音声が、ほかの機器やアプリで正しく再生できないことがあります。そのときは「詳細設定」の **常に再エンコード** をオンにして、もう一度変換してください。変換時間は長くなります。"),
            "en": ("What “Repackage only” means", "An audio or video file is a container holding audio data. When the audio inside can be used as it is in the new format, the app changes only the container without re-encoding. Examples are making an M4A from an MP4 video that holds AAC audio, or converting MP3 to MP3.\n\nIn that case the file in the list shows **Repackage only**. Quality stays exactly the same, and converting finishes very quickly.\n\nWhen the audio does need to be re-encoded, it takes time in proportion to its length.\n\n## If the result doesn’t play well\n\nA repackaged file may occasionally not play correctly on another device or app. If so, turn on **Always Re-encode** under **More Options** and convert again. It takes longer."),
        }),
        ("options", {
            "ja": ("音質を変える（詳細設定）", "リストの「詳細設定」を開くと、次のものを選択できます。\n\n- **音質**: 低・中・高。圧縮の形式（MP3・M4A・Opus・OGG・WMA・AC3）で、再エンコードする音声にのみ適用されます。音質を上げるとサイズが大きくなります。\n- **常に再エンコード**: 入れ物だけを替えられるときも、再エンコードします。変換後の音声が正しく再生できない場合にオンにしてください。\n\nロスレス・非圧縮の形式（FLAC・Apple Lossless・WAV・AIFF）には、音質の設定はありません。"),
            "en": ("Changing quality (More Options)", "Open **More Options** in the list to choose the following.\n\n- **Quality**: Small, Standard, or High. Applies to compressed formats (MP3, M4A, Opus, OGG, WMA, AC3), and only to files that are re-encoded. Higher quality means larger files.\n- **Always Re-encode**: re-encodes even when only the container could be changed. Use this if a result doesn’t play well.\n\nLossless and uncompressed formats (FLAC, Apple Lossless, WAV, AIFF) have no quality setting."),
        }),
        ("tags", {
            "ja": ("曲名などのタグとアートワーク", "曲名・アーティスト名・アルバム名などのタグは、変換後のファイルに引き継ぎます。\n\n## 引き継がないもの\n\n- **アートワーク（表紙の画像）**: 変換後のファイルには入りません。\n- **AC3 に変換したときのタグ**: AC3 はタグを保存できない形式のため、曲名なども残りません。"),
            "en": ("Tags such as titles, and artwork", "Tags such as title, artist, and album are carried over to the converted file.\n\n## What is not carried over\n\n- **Artwork (the cover image)**: it is not included in the converted file.\n- **Tags when converting to AC3**: AC3 can’t hold tags, so titles and the like are not kept."),
        }),
        ("cannot-convert", {
            "ja": ("変換できない音声", "- **著作権保護（DRM）された音声**: Apple Music の曲や、購入した保護付きの曲などは変換できません。\n- **破損しているファイル**: 途中までしか読み込めない音声は、読み込めたところまでを変換し、元より短くなったことをお知らせします。\n- **特殊なコーデックの音声**: 対応していないコーデックの音声は変換できません。\n- **音声が含まれていない動画**\n\n変換できなかった音声には、リストに理由が表示されます。\n\n音楽や動画をインターネットからダウンロードする機能はありません。"),
            "en": ("Audio that can’t be converted", "- **Copy-protected (DRM) audio**: Apple Music songs, purchased songs with protection, and the like can’t be converted.\n- **Damaged files**: if a file can only be read partway, the readable part is converted and you are told it came out shorter than the original.\n- **Audio in an unusual codec**: audio in a codec that isn’t supported can’t be converted.\n- **Videos with no sound**\n\nFor a file that couldn’t be converted, the reason is shown in the list.\n\nThere is no feature for downloading music or videos from the internet."),
        }),
    ]),
    ("originals", "trash", {"ja": "元のファイル・ゴミ箱・履歴", "en": "Originals, Trash, and History"}, [
        ("originals", {
            "ja": ("変換後、元のファイルをどうするか", "変換の前に、「変換後の元ファイル」で **残す** か **ゴミ箱に移動** を選択できます。最初は「残す」です。\n\n「ゴミ箱に移動」を選択しても、元のファイルがすぐに削除されることはありません。このアプリの中のゴミ箱に移動するだけで、いつでも元の場所に復元できます。アプリが元のファイルを直接削除することはありません。\n\n## 必ず残すもの\n\n万一に備えて、次のものは「ゴミ箱に移動」を選択していても残します。\n\n- iCloud Drive・ネットワーク上のフォルダ・外付けストレージにあるファイル\n- 写真から選択した動画と、ほかのアプリの「共有」から受け取ったファイル（写真 App または共有元のアプリに残ります）\n- 音声を取り出した元の動画\n- 変換後の音声が元と完全に一致するか確認できなかったときの、元のファイル"),
            "en": ("What happens to originals after converting", "Before converting, choose **Keep** or **Move to Trash** under **Originals after converting**. It starts on Keep.\n\nEven with Move to Trash, originals are not deleted right away. They are only moved to the Trash inside this app, and you can put them back at any time. The app never deletes an original file directly.\n\n## What is always kept\n\nTo be safe, the following are kept even when you choose Move to Trash.\n\n- Files on iCloud Drive, network folders, or external drives\n- Videos chosen from Photos, and files received from another app’s share sheet (they stay in Photos or the app they came from)\n- The original video when audio is taken from a video\n- Originals when the app couldn’t confirm the new file has everything in it"),
        }),
        ("trash", {
            "ja": ("ゴミ箱から復元する・完全に削除する", "最初の画面の右上の時計のボタンから **履歴** を開き、いちばん上の **ゴミ箱** をタップします。\n\n- **復元**: 元の場所に戻します。元の場所に同じ名前のファイルがあっても上書きせず、番号を付けて戻します。元の場所に保存できないときは、「このiPhone内」>「Audio Shift」に復元します。\n- **完全に削除**: そのファイルを削除します。この操作は取り消せません。\n- **空にする**: ゴミ箱の中身をすべて削除します。この操作は取り消せません。\n\nゴミ箱の中身は、自動では削除されません。空き容量を増やすには、完全に削除してください。\n\nアプリを削除すると、ゴミ箱の中身もすべて削除されます。"),
            "en": ("Putting back from the Trash, and deleting permanently", "Open **History** from the clock button at the top right of the first screen, then tap **Trash** at the top.\n\n- **Put Back**: returns the file to where it was. If a file with the same name is there, it isn’t overwritten; a number is added. If it can’t be written there, it goes to On My iPhone > Audio Shift.\n- **Delete Permanently**: deletes that file. This can’t be undone.\n- **Empty**: deletes everything in the Trash. This can’t be undone.\n\nNothing in the Trash is deleted automatically. To free up space, delete items permanently.\n\nDeleting the app also deletes everything in the Trash."),
        }),
        ("history", {
            "ja": ("履歴で、変換した音声の場所を確認する", "最初の画面の右上の時計のボタンから **履歴** を開くと、これまでに変換した音声と、保存した場所が表示されます。\n\n- **フォルダ**: 保存したフォルダを、アプリの中で開きます。\n- **再生**: その場で再生します。\n- **共有**: ほかのアプリに渡します。\n\n履歴の上の「保存先フォルダ」からも、保存先を開けます。\n\nあとからファイルの名前を変更したり、別の場所へ移動したりしても、多くの場合は追跡して表示します。見つからないときは、その旨を表示します。\n\n履歴を削除しても、変換後の音声は削除されません。"),
            "en": ("Using History to find converted files", "Open **History** from the clock button at the top right of the first screen to see the files you’ve converted and where they were saved.\n\n- **Folder**: opens the save location inside the app.\n- **Play**: plays the file right there.\n- **Share**: sends it to another app.\n\nYou can also open save locations from **Save Folders** at the top of History.\n\nIf you later rename a file or move it elsewhere, History can usually still follow it. If it can’t be found, you are told so.\n\nRemoving history does not delete the converted files."),
        }),
    ]),
    ("background", "clock.arrow.circlepath", {"ja": "変換中のこと", "en": "While Converting"}, [
        ("background", {
            "ja": ("ほかのアプリを使っている間も変換を続ける", "iOS 26 以降では、変換中にほかのアプリへ切り替えても、変換が続きます。進行状況はロック画面などに表示され、そこからキャンセルすることもできます。\n\n変換中の画面に「ほかのアプリの使用中も変換は続きます。」と表示されていれば、続けられる状態です。\n\n## 続かないことがあるとき\n\n- iPhone の負荷が高いときなどは、iOS が変換を中断することがあります。そのときはアプリに戻ると「変換を続ける」と表示されるので、タップして再開してください。中断した音声の最初からやり直します。\n- iOS 26 より前では、変換が完了するまでアプリを開いたままにしてください。短い変換なら、切り替えてもそのまま完了することがあります。"),
            "en": ("Keep converting while you use other apps", "On iOS 26 or later, converting continues even if you switch to another app. Progress appears on the Lock Screen and elsewhere, and you can stop it from there.\n\nIf the converting screen says “Continues while you use other apps,” it is able to continue.\n\n## When it may not continue\n\n- iOS may interrupt converting, for example when your iPhone is busy. When you return to the app you’ll see **Continue**; tap it to resume. The file that was interrupted starts over from its beginning.\n- Before iOS 26, keep the app open until converting finishes. A short conversion may still finish after you switch apps."),
        }),
        ("retry", {
            "ja": ("失敗した音声・キャンセルした音声を再試行する", "変換できなかった音声があると、完了した画面の下に **○件を再試行** と表示されます。キャンセルしたときは **残り○件を変換** です。\n\nタップすると、変換できなかった音声だけをもう一度変換します。変換が完了した音声はそのままで、同じファイルが二重にできることはありません。\n\n- 変換はできたのに保存だけに失敗した音声は、変換をやり直さず、保存からやり直します。\n- 1件の音声の途中からは再開できません。その音声の最初からになります。\n- 音声が含まれていない動画だった、保護された音声だった、など、何度試しても同じ結果になるものには表示されません。\n\n完了した画面を閉じたあとは再試行できません。音声を選択し直してください。"),
            "en": ("Retrying failed or canceled files", "If some files couldn’t be converted, **Retry Files** appears at the bottom of the finished screen. If you canceled, it reads **Convert Remaining Files**.\n\nTap it to convert only the files that didn’t finish. Files already converted are left alone, so no file is made twice.\n\n- If a file converted but couldn’t be saved, only the saving is done again.\n- A file can’t resume from the middle; it starts over from its beginning.\n- The button doesn’t appear for failures that would repeat every time, such as a video with no sound, or protected audio.\n\nOnce you close the finished screen you can no longer retry. Choose the audio again."),
        }),
    ]),
    ("purchase", "cart", {"ja": "無料の件数と購入", "en": "Free Files and Purchase"}, [
        ("free-limit", {
            "ja": ("無料で変換できる件数", "3件まで、無料で変換できます。無料のあいだも、形式や機能に違いはありません。自分の音声が正しく変換できるかを確かめてから、購入を決められます。\n\n- 数えるのは、変換できた音声だけです。失敗・キャンセルした音声は数えません。\n- 途中で切れて元より短くなった音声も数えません。\n- 残りの件数は、リストの下と **設定** で確認できます。\n- アプリを入れ直しても、使った件数は元に戻りません。\n\n残りより多い件数を選択したときは、購入するか、無料分の件数だけ先に変換するかを選択できます。"),
            "en": ("How many files you can convert for free", "You can convert up to 3 files for free. The free version has the same formats and features, so you can make sure your own audio converts properly before deciding to buy.\n\n- Only files that converted successfully are counted. Failed or canceled ones are not.\n- Files that came out shorter than the original because they were cut off are not counted either.\n- The number remaining is shown below the list and in **Settings**.\n- Reinstalling the app does not reset the count.\n\nIf you choose more files than you have left, you can either buy, or convert just the free ones for now."),
        }),
        ("purchase", {
            "ja": ("件数制限の解除（購入と復元）", "**件数無制限** を購入すると、件数の制限なく変換できます。一度のお支払いでずっと使え、月額料金はありません。\n\n購入は、**設定** の「購入・復元」、または無料分を使い切ったときに表示される画面から行えます。金額は、その画面に表示されます（日本は ¥500、米国は $6.99。国や地域によって異なります）。\n\n## 機種変更・入れ直しのあと\n\n同じ Apple Account でサインインしていれば、購入は引き継がれます。反映されないときは、**設定** の「購入・復元」から **購入を復元** をタップしてください。\n\n## 返金\n\n返金は Apple が取り扱います。Apple の「問題を報告する」（reportaproblem.apple.com）から申請してください。"),
            "en": ("Removing the limit (buying and restoring)", "Buying **Unlimited** lets you convert without a limit on the number of files. You pay once, with no subscription.\n\nYou can buy from **Buy or Restore** in **Settings**, or from the screen that appears when you have used up your free conversions. The price is shown on that screen ($6.99 in the U.S., ¥500 in Japan; it varies by country or region).\n\n## After changing iPhones or reinstalling\n\nYour purchase carries over as long as you’re signed in with the same Apple Account. If it doesn’t show up, tap **Restore Purchase** under **Buy or Restore** in **Settings**.\n\n## Refunds\n\nRefunds are handled by Apple. Request one at Apple’s Report a Problem page (reportaproblem.apple.com)."),
        }),
    ]),
    ("settings", "gearshape", {"ja": "設定", "en": "Settings"}, [
        ("language-appearance", {
            "ja": ("言語と外観（ダークモード）を変更する", "最初の画面の左上の歯車のボタンから **設定** を開きます。\n\n- **外観**: 自動・ライト・ダークから選択できます。「自動」は iPhone の設定に合わせます。\n- **言語**: タップすると設定 App が開き、このアプリだけの言語を選択できます。日本語・英語・フランス語に対応しています。それ以外の言語の iPhone では、英語で表示します。"),
            "en": ("Changing the language and appearance (Dark Mode)", "Open **Settings** from the gear button at the top left of the first screen.\n\n- **Appearance**: choose Automatic, Light, or Dark. Automatic follows your iPhone’s setting.\n- **Language**: opens the Settings app, where you can choose a language for this app only. Japanese, English, and French are supported. On an iPhone set to any other language, the app is shown in English."),
        }),
        ("licenses", {
            "ja": ("使用しているオープンソースのソフトウェア", "このアプリは、音声の変換に次のオープンソースのソフトウェアを使用しています。\n\n- **FFmpeg**（LGPL v2.1 以降）\n- **LAME**（LGPL）\n- **Opus・libogg・libvorbis**（BSD ライセンス）\n\nライセンスの全文は、**設定** の「ライセンス情報」で確認できます。"),
            "en": ("Open-source software used", "This app uses the following open-source software to convert audio.\n\n- **FFmpeg** (LGPL v2.1 or later)\n- **LAME** (LGPL)\n- **Opus, libogg, and libvorbis** (BSD licenses)\n\nThe full license texts are in **Settings** under **Components and Licenses**."),
        }),
    ]),
]

out = []
for lang in ("ja", "en"):
    for ci, (slug, icon, names, articles) in enumerate(HELP, 1):
        out.append({
            "service": "audioshift", "lang_code": lang, "slug": slug, "name": names[lang], "icon": icon, "sort_order": ci * 10,
            "articles": [
                {"slug": a_slug, "title": texts[lang][0], "body": texts[lang][1], "sort_order": ai * 10, "is_published": True}
                for ai, (a_slug, texts) in enumerate(articles, 1)
            ],
        })
print(json.dumps(out, ensure_ascii=False, indent=2))
