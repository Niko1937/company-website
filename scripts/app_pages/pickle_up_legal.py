# The Pickle Up privacy policy and support FAQ (ja/en), kept apart from the app page's text in pickle_up.py.
# Written from the app's own docs (pickle-up repo: docs/BACKEND.md, FEATURES.md, PRICING.md, STORE.md); update
# them together when the app changes how it handles information.


UPDATED = {'ja': '2026年12月12日', 'en': 'December 12, 2026'}

PRIVACY_LEAD = {
    'ja': 'Quests Bay Pte. Ltd.（以下「当社」）は、スマートフォン向けアプリ「Pickle Up」（以下「本アプリ」）で扱う情報について、以下のとおり定めます。',
    'en': 'This policy explains how Quests Bay Pte. Ltd. (“we”) handles information in the Pickle Up app for smartphones (“the app”).',
}

SUPPORT_LEAD = {
    'ja': '困ったときは、まず下のよくある質問をご覧ください。解決しないときは、お問い合わせフォームからご連絡ください。',
    'en': 'If something isn’t working as you expect, start with the questions below. If they don’t help, send us a message through the contact form.',
}

PRIVACY_SECTIONS = {
    'ja': [
        ('summary', '1. 要点', '''<ul>
<li>撮った動画は、お使いのスマートフォンの中だけに保存します。動画をサーバーに送ることはありません。</li>
<li>動画の解析（人の姿勢、ボール、ラリーの区切り、スコア）も、すべてスマートフォンの中で行います。</li>
<li>記録と解析の結果は、アカウントにバックアップします。ログインは必須ではありません。必要になったとき、本アプリが匿名のアカウントを自動で作ります（3章）。</li>
<li>AI コーチを使ったときだけ、端末で計算した数値を送ります。動画や画像は送りません（3章）。</li>
<li>機能ごとの1日の利用回数などの匿名の統計を送ります。設定からいつでも止められます（3章）。</li>
<li>情報を売ることはありません。広告やトラッキングにも使いません。</li>
</ul>'''),
        ('device', '2. スマートフォンの中だけに保存する情報', '''<p>次の情報は、お使いのスマートフォンの中の、本アプリ専用の場所に保存します。当社のサーバーには送りません。</p>
<ul>
<li>撮った動画と、その音声</li>
<li>動画のサムネイル</li>
<li>骨格とボールの解析ファイル（動画なしで骨格を再生するためのもの）</li>
<li>ボイスオーバーの音声</li>
<li>端末ごとの設定（画面の明るさ、言語、単位、通知、振動など）</li>
</ul>
<p>解析では、選手を見分けるために、映っている人の位置や服の色を使います。顔を認識したり、誰なのかを特定したりはしません。</p>
<p>録画を声で始めたり止めたりする機能（「スタート」「ストップ」）は、声をこの端末の中だけで聞き取ります。声を外部に送ったり、録音したりはしません。</p>
<p>試合の録画中は、点数のコール（英語の数字、「Correction」「Undo」）を、この端末の中だけで聞き取ります。聞き取った音声や文字は保存も送信もせず、読み取った点数だけを試合の記録に使います。設定でオフにできます。</p>'''),
        ('server', '3. サーバーに送る情報と、その目的', '''<h3>アカウント</h3>
<p>AI コーチ、購入、記録のバックアップなど、サーバーが必要な機能を初めて使うとき、本アプリが匿名のアカウントを自動で作ります。名前やメールアドレスは要りません。ログインに使う鍵は、端末のキーチェーン（キーストア）にだけ保存します。iPhone では、アプリを削除してもこの鍵が残り、入れ直すと同じアカウントを使います。</p>
<p>設定 › アカウントの「アカウントを作成／ログイン」から、メールアドレス、Google、Apple、パスキーのいずれかで、いつでも任意にアカウントを作れます。そのとき、メールアドレスなど、ログインに必要な情報を受け取ります。メールアドレスは、確認コードやログインのために使います。</p>
<h3>記録のバックアップと引き継ぎ</h3>
<p>記録と解析の結果をアカウントに保存します。アカウントを作ってログインすれば、新しいスマートフォンにも引き継げます。保存するのは次の情報です。</p>
<ul>
<li>動画の情報（撮影日、長さ、メモ、お気に入り、使ったパドル、コートの四隅の位置など）。動画のファイルそのものは送りません</li>
<li>解析の結果（ラリーの区切り、スコア、打球の位置と高さ、自分として選んだ人）</li>
<li>試合と練習の記録、場面メモ、描き込み、手で付けた着地点、タグとフォルダ</li>
<li>プロフィール（呼び名、レベル、利き手、目標など）、週の目標、登録したパドル（メーカー、モデル、重さ、形、購入日）</li>
<li>AI コーチの答え</li>
</ul>
<h3>AI コーチ</h3>
<p>AI コーチのボタンを押したときだけ、端末で計算した数値（スコアや打球・ラリーのまとめなど）と、レベル・利き手・表示言語などの選択肢を送ります。動画や画像は送りません。</p>
<p>アドバイスの作成には、Amazon Web Services（AWS）の Amazon Bedrock を通じて、Anthropic 社の AI モデル「Claude」を使います。</p>
<h3>購入</h3>
<p>「Pickle Up プレミアム」は、App Store または Google Play で購入します。支払いの情報（カード番号など）を当社が受け取ることはありません。購入の状態は RevenueCat 社のサービスで管理し、当社はアカウントごとのプランと AI コーチの使った回数を保存します。RevenueCat には、当社が付けたアカウントの ID と購入の記録が渡ります。</p>
<h3>利用状況の統計</h3>
<p>どの機能がどれくらい使われているかを、利用者全体でまとめて見て、アプリの改善に役立てるために、匿名の統計を送ります。送るのは、決まった機能（録画の開始、動画の読み込み、練習の記録など）の1日ごとの利用回数と、アプリのバージョン、OS の種類、表示言語、日付（時刻なし）だけです。画面の案を比べる試験をするときは、その案の名前も送ります。</p>
<p>名前、メールアドレス、アカウント ID、端末 ID、広告 ID、位置情報、動画、記録の内容、入力した文章は送りません。統計をアカウントや端末と結び付けることもありません。</p>
<p>統計は、最初から送る設定になっています。設定 › プライバシーとデータの「使い方の統計を送る」をオフにすると、送るのをやめ、まだ送っていない分も消します。</p>
<h3>通信の記録と利用状況の分析</h3>
<p>サービスの提供と安全のため、通信の IP アドレスを最大30日保存します。IP アドレスから推定したおおよその地域（国・地方・都市）は、個人を特定しない件数に集計して、利用状況の分析とサービスの改善に使います。月ごとの利用者数を数えるため、その月のあいだだけ、IP アドレスを元に戻せない形（月ごとの秘密の値を使ったハッシュ）で扱い、月が終わると秘密の値を消して個人に結び付かないようにします。地域ごとのキャンペーンなど、個人に結び付けて使うときは、別に同意をいただきます。</p>
<p>また、サービスの改善のため、アカウントごとの利用の状況（使った日、作った記録の数、AI コーチの回数、プランの状態）を、名前やメールアドレスを含まない形で分析します。アカウントを削除すると、それまでの分析のデータは、どのアカウントのものか分からなくなります。</p>
<p>サーバーの動作の記録には、メモや AI への入力、画像などの個人的な内容を書きません。</p>
<h3>通知</h3>
<p>練習のリマインダーと、分析が終わったときのお知らせは、スマートフォンの中で作って表示します。通知のために、当社のサーバーへ情報を送ることはありません。</p>'''),
        ('providers', '4. 委託先と保存場所', '''<p>当社は、次の事業者のサービスを使って本アプリを運営しています。</p>
<div class="table-wrap"><table>
<tr><th>Amazon Web Services, Inc.</th><td>アカウント、記録のバックアップ、AI コーチの受け付け、利用状況の統計の保存と処理。シンガポール リージョンに保存します。確認コードのメールも AWS から送ります。</td></tr>
<tr><th>Anthropic, PBC（Amazon Bedrock 経由）</th><td>AI コーチのアドバイスの作成。処理は、シンガポールに限らず、AWS の世界各地のリージョンで行われることがあります。</td></tr>
<tr><th>RevenueCat, Inc.</th><td>App Store と Google Play での購入の状態の管理</td></tr>
<tr><th>Apple Inc.・Google LLC</th><td>アプリの配信、購入と支払い、Apple または Google でのログイン（選んだ場合）</td></tr>
</table></div>
<p>Apple、Google、RevenueCat が扱う情報は、それぞれのプライバシーポリシーに従って扱われます。</p>'''),
        ('retention', '5. 保存期間', '''<div class="table-wrap"><table>
<tr><th>記録のバックアップ、プロフィール、AI コーチの答え、購入の状態</th><td>アカウントを削除するまで。端末で削除した記録は、サーバーからも削除します。</td></tr>
<tr><th>AI コーチに送った数値と、作ったアドバイス（サーバーの処理用）</th><td>180日</td></tr>
<tr><th>利用状況の統計</th><td>最大30日</td></tr>
<tr><th>IP アドレスを含む通信の記録</th><td>最大30日</td></tr>
<tr><th>地域ごとの件数、アカウントごとの利用の分析</th><td>2年（個人を特定しない月ごとの合計の件数は、期限を設けずに保存することがあります）</td></tr>
<tr><th>障害に備えたバックアップ</th><td>最大35日</td></tr>
</table></div>
<p>アカウントを削除したときの扱いは、9章をご覧ください。</p>'''),
        ('permissions', '6. 端末の機能へのアクセス', '''<div class="table-wrap"><table>
<tr><th>カメラ</th><td>試合や練習を撮影するため</td></tr>
<tr><th>マイク</th><td>動画に音声を記録するため、打球音を聞き取るため、「スタート」「ストップ」の声の操作、試合中の点数のコールの聞き取り、ボイスオーバーの録音のため</td></tr>
<tr><th>音声認識</th><td>「スタート」「ストップ」の声を、端末の中で聞き取るため（使う場合だけ）</td></tr>
<tr><th>写真</th><td>アプリの外で撮った動画を取り込むため、また選んだ動画を写真アプリ（ギャラリー）に保存するため</td></tr>
<tr><th>通知</th><td>練習のリマインダーと、分析が終わったときのお知らせを表示するため</td></tr>
</table></div>
<p>いずれも、許可していただいた場合にだけ使います。許可は、端末の設定アプリからいつでも変えられます。</p>'''),
        ('people', '7. 映っている方と、顔のぼかし', '''<p>動画には、一緒にプレーする方や周りの方が映ることがあります。撮影する前に、映る方の了承を得てください。動画を共有するときも同様です。</p>
<p>動画やハイライトを共有するときは、ほかの人の顔に自動でぼかしを入れたコピーを作ります。自分の顔もぼかすかどうかは、設定 › プライバシーとデータの「自分の顔もぼかす」で決められ（最初はオフ）、共有のたびにも選べます。解析が終わっていない動画は顔の位置が分からないため、ぼかせません。顔の位置は解析で見つけた骨格から推定するため、小さく映った人など、骨格が見つからない人の顔はぼかされないことがあります。共有する前にご確認ください。元の動画と、写真アプリに保存した動画は変わりません。</p>'''),
        ('sharing', '8. 共有と第三者への提供', '''<p>動画や画像の共有と、写真アプリへの保存は、操作したときにだけ、選んだ先に対して行います。</p>
<p>当社は、本アプリの情報を売ることはありません。広告やトラッキングにも使いません。本アプリには、広告や行動の追跡のための外部のツールを組み込んでいません。4章の委託先のほかに、本アプリの情報を第三者に提供することはありません。ただし、法令に基づいて求められた場合を除きます。</p>'''),
        ('delete', '9. 情報の削除', '''<h3>動画</h3>
<ul>
<li>1本ずつ: 動画の画面から削除できます。分析のある動画は「動画だけ削除」を選ぶと、動画のファイルだけを消して、骨格や打球を動画なしで見られます。</li>
<li>まとめて: 動画ライブラリやフォルダの「選択」で、複数の動画をまとめて削除できます。</li>
<li>容量を空ける: 設定 › プライバシーとデータの「容量を空ける」で、大きい動画や古い動画を選んで削除できます。分析のある動画は動画のファイルだけを消して、分析と記録を残します。分析のない動画は、記録ごと消えます。</li>
<li>フォルダ: フォルダを削除するとき、「フォルダだけ削除（動画は残す）」か「フォルダと中の動画を削除」を選べます。</li>
</ul>
<h3>すべてのデータ</h3>
<p>設定 › プライバシーとデータの「すべてのデータを削除」で、この端末の動画、記録、設定をすべて削除できます。ログインしている場合、アカウントに保存した記録は消えず、次の同期でこの端末に戻ります。サーバーのデータも消すには、アカウントを削除してください。写真アプリに保存した動画は残ります。</p>
<h3>アカウント</h3>
<p>設定 › アカウントの「アカウントを削除」で、アカウントと、サーバーの記録、AI コーチの結果、残りの回数を削除できます。自動で作った匿名のアカウントも、同じように削除できます。この端末に入っていた、そのアカウントの動画・記録・設定も削除します。アプリを削除したあとでも、<a href="../delete-account/">アカウントとデータの削除</a>から申し込めます。</p>
<ul>
<li>サーバーのデータは、削除を受け付けたあと、まもなく削除します。</li>
<li>解約の傾向などを分析するため、個人を特定できない形にした利用データを2年間保持します。保持するのは、試合と練習の数値、プランと利用回数などです。名前、メモ、入力した文章、メールアドレス、各種の ID は保持しません。同じメールアドレスなどで登録し直しても、新しいアカウントになり、保持したデータとは結び付きません。</li>
<li>アカウントを削除したという記録（アカウントの番号と削除した日時だけ。名前やメールアドレスは含みません）を約400日残します。削除のあとに、ほかの端末からの同期や、解約していない有料プランの更新の知らせが届いても、削除したアカウントにデータが作り直されないようにするためです。</li>
<li>有料プランは自動では解約されません。App Store または Google Play で解約してください。</li>
<li>RevenueCat にある購入の記録の削除を希望する場合は、お問い合わせください。</li>
</ul>
<p>本アプリを端末から削除すると、本アプリ専用の場所にある情報も削除されます。写真アプリに保存した動画は残ります。</p>'''),
        ('children', '10. お子さまの利用', '''<p>お子さまが本アプリを使う場合は、保護者の方の同意のもとでご利用ください。お子さまの情報が、保護者の方の同意なく送られたと思われる場合は、お問い合わせください。確認のうえ削除します。</p>'''),
        ('changes', '11. 本ポリシーの変更', '''<p>本ポリシーを変更するときは、このページでお知らせします。情報の扱いが大きく変わるときは、本アプリでもお知らせし、あらためて同意をお願いします。</p>'''),
        ('contact', '12. お問い合わせ', '''<p>本ポリシーについてのご質問や、ご自身の情報の開示・訂正・削除のご希望は、お問い合わせフォームからご連絡ください。</p>
<div class="contact"><p>Quests Bay Pte. Ltd.<br>68 Circular Road, #02-01, Singapore 049422（シンガポール）<br><a href="/ja/apps/pickle-up/support/#contact">お問い合わせフォーム</a></p></div>'''),
    ],
    'en': [
        ('summary', '1. In short', '''<ul>
<li>The videos you film stay on your phone. We never upload them.</li>
<li>Videos are analysed on your phone too: body positions, the ball, rallies and the score.</li>
<li>Your records and analysis results are backed up to an account. You don’t have to sign in: when needed, the app creates an anonymous account for you (section 3).</li>
<li>Only when you use the AI coach, the app sends numbers worked out on your phone. No videos or images are sent (section 3).</li>
<li>The app sends anonymous statistics, such as how many times a day each feature is used. You can turn them off in Settings at any time (section 3).</li>
<li>We never sell your information or use it for advertising or tracking.</li>
</ul>'''),
        ('device', '2. What stays on your phone', '''<p>The following is kept in the app’s own storage on your phone and is never sent to our servers:</p>
<ul>
<li>The videos you film, with their sound</li>
<li>Video thumbnails</li>
<li>Skeleton and ball analysis files (used to replay skeletons without the video)</li>
<li>Voice-over recordings</li>
<li>Settings for this phone (appearance, language, units, notifications, haptics and so on)</li>
</ul>
<p>To tell players apart, the analysis uses where people stand and the colours of their clothes. It does not recognise faces or identify anyone.</p>
<p>When you start or stop recording by voice (“Start” and “Stop”), your voice is recognised on this phone only. It is never sent anywhere or recorded.</p>
<p>While a match is being recorded, score calls (English numbers, “Correction” and “Undo”) are recognised on this phone only. The audio and the words heard are never stored or sent anywhere; only the score read from them is used in the match record. You can turn this off in settings.</p>'''),
        ('server', '3. What we send, and why', '''<h3>Your account</h3>
<p>The first time you use a feature that needs our servers, such as the AI coach, a purchase or backing up your records, the app quietly creates an anonymous account. No name or email address is needed. The key used to sign in is kept only in your phone’s keychain (keystore). On iPhone, the key stays even if you delete the app, so reinstalling picks up the same account.</p>
<p>You can create a full account at any time, if you wish, with email, Google, Apple or a passkey: go to Settings › Account › Create account / Sign in. We then receive what is needed to sign you in, such as your email address. We use your email address for verification codes and signing in.</p>
<h3>Backing up your records</h3>
<p>Your records and analysis results are saved to your account. Create an account and sign in, and they move to a new phone with you. We save:</p>
<ul>
<li>Video details (date, length, notes, favourites, the paddle used, court corner positions and so on). The video files themselves are never sent</li>
<li>Analysis results (rallies, the score, shot positions and heights, and which player is you)</li>
<li>Match and practice records, scene notes, drawings, landing spots you tagged, tags and folders</li>
<li>Your profile (name, level, dominant hand, goals and so on), weekly goals, and your paddles (maker, model, weight, shape and purchase date)</li>
<li>AI coach answers</li>
</ul>
<h3>AI coach</h3>
<p>Only when you tap the AI coach button, the app sends numbers worked out on your phone (score, shot and rally summaries and so on) with your level, dominant hand and app language. No videos or images are sent.</p>
<p>The advice is written by Claude, an AI model from Anthropic, through Amazon Bedrock on Amazon Web Services (AWS).</p>
<h3>Purchases</h3>
<p>Pickle Up Premium is bought through the App Store or Google Play. We never receive your payment details, such as card numbers. Purchases are managed with RevenueCat, and we keep each account’s plan and how many AI Coach sessions it has used. RevenueCat receives the account ID we assign and the purchase records.</p>
<h3>Usage statistics</h3>
<p>To see which features are used across all players, and so decide what to improve, the app sends anonymous statistics. We send only how many times a day a fixed set of features was used (such as starting a recording, importing a video or logging practice), with the app version, the operating system, the app language and the date (without the time). When we test two versions of a screen, the name of the version you see is sent too.</p>
<p>We never send your name, email address, account ID, device ID, advertising ID, location, videos, the content of your records or anything you type. We don’t link the statistics to your account or your phone.</p>
<p>Usage statistics are on by default. Turn off Send usage statistics in Settings › Privacy and data to stop sending them; anything not yet sent is deleted too.</p>
<h3>Connection logs and usage analysis</h3>
<p>To run the service and keep it secure, we keep the IP address of each connection for up to 30 days. We estimate a rough location (country, region and city) from it and use only totals that identify no one to understand usage and improve the service. To count monthly users, IP addresses are kept during that month only in a form that can’t be reversed (hashed with a monthly secret); at the end of the month the secret is deleted, so they can no longer be linked to anyone. If we ever want to use your location in a way linked to you, such as a local campaign, we will ask for your consent first.</p>
<p>To improve the service, we also analyse how each account is used (days used, the number of records created, AI coach use and plan status), without names or email addresses. If you delete your account, this data can no longer be linked to it.</p>
<p>Our server logs never contain personal content such as your notes, what is sent to the AI, or images.</p>
<h3>Notifications</h3>
<p>Practice reminders and analysis-finished alerts are created and shown by your phone itself. Nothing is sent to our servers for them.</p>'''),
        ('providers', '4. Service providers and where data is kept', '''<p>We use the following companies to run the app.</p>
<div class="table-wrap"><table>
<tr><th>Amazon Web Services, Inc.</th><td>Accounts, record backups, AI coach requests, and storing and processing usage statistics. Data is kept in the Singapore region. Verification emails are also sent through AWS.</td></tr>
<tr><th>Anthropic, PBC (through Amazon Bedrock)</th><td>Writing AI coach advice. Processing may take place in any AWS region worldwide, not only Singapore.</td></tr>
<tr><th>RevenueCat, Inc.</th><td>Managing purchases made on the App Store and Google Play</td></tr>
<tr><th>Apple Inc. and Google LLC</th><td>Distributing the app, purchases and payment, and signing in with Apple or Google (if you choose to)</td></tr>
</table></div>
<p>Information handled by Apple, Google and RevenueCat is subject to their own privacy policies.</p>'''),
        ('retention', '5. How long we keep it', '''<div class="table-wrap"><table>
<tr><th>Record backups, profile, AI coach answers and purchase status</th><td>Until you delete your account. Records you delete on your phone are deleted from our servers too.</td></tr>
<tr><th>Numbers sent to the AI coach, and the advice written (for processing on our servers)</th><td>180 days</td></tr>
<tr><th>Usage statistics</th><td>Up to 30 days</td></tr>
<tr><th>Connection logs, including IP addresses</th><td>Up to 30 days</td></tr>
<tr><th>Location totals and per-account usage analysis</th><td>2 years (monthly totals that identify no one may be kept without a time limit)</td></tr>
<tr><th>Backups for disaster recovery</th><td>Up to 35 days</td></tr>
</table></div>
<p>For what happens when you delete your account, see section 9.</p>'''),
        ('permissions', '6. Access to your phone’s features', '''<div class="table-wrap"><table>
<tr><th>Camera</th><td>To film matches and practice</td></tr>
<tr><th>Microphone</th><td>To record sound with your videos, hear paddle hits, listen for “Start” and “Stop”, hear score calls during a match, and record voice-overs</td></tr>
<tr><th>Speech recognition</th><td>To recognise “Start” and “Stop” on the phone itself (only if you use it)</td></tr>
<tr><th>Photos</th><td>To bring in videos filmed outside the app, and to save videos you choose to your Photos app or gallery</td></tr>
<tr><th>Notifications</th><td>To show practice reminders and let you know when analysis has finished</td></tr>
</table></div>
<p>Each is used only if you allow it. You can change this at any time in your phone’s Settings.</p>'''),
        ('people', '7. People in your videos, and face blur', '''<p>Your videos may show the people you play with and others nearby. Please get their agreement before you film them, and before you share a video.</p>
<p>When you share a video or highlight, the app makes a copy with other people’s faces blurred automatically. Whether your own face is blurred too is up to you: Blur my face too in Settings › Privacy and data (off at first), and you can choose again each time you share. Videos whose analysis hasn’t finished can’t be blurred, as the faces haven’t been located yet. Faces are located from the skeletons found during analysis, so people whose skeleton isn’t found, such as those far away, may not be blurred. Please check before you share. Your original video, and videos saved to your Photos app, are not changed.</p>'''),
        ('sharing', '8. Sharing and third parties', '''<p>Videos and images are shared or saved to your Photos app only when you do so, and only to where you choose.</p>
<p>We never sell information from the app, and we never use it for advertising or tracking. The app contains no third-party tools for advertising or for tracking what you do. Apart from the providers in section 4, we don’t give information from the app to anyone, unless the law requires us to.</p>'''),
        ('delete', '9. Deleting your information', '''<h3>Videos</h3>
<ul>
<li>One at a time: delete a video from its screen. For a video with analysis, choose Delete video only to remove just the video file and keep watching its skeletons and shots without the video.</li>
<li>Several at once: tap Select in the video library or a folder, then delete the videos you pick.</li>
<li>Free up space: in Settings › Privacy and data, choose Free up space and pick large or old videos to delete. Videos with analysis lose only the video file; their analysis and records stay. Videos without analysis are deleted with their record.</li>
<li>Folders: when you delete a folder, choose Delete folder only (keep videos), or delete the folder and the videos in it.</li>
</ul>
<h3>All data</h3>
<p>Delete all data, in Settings › Privacy and data, removes every video, record and setting from this phone. If you are signed in, the records saved to your account are not deleted and come back at the next sync. To delete them from our servers too, delete your account. Videos saved to your Photos app stay there.</p>
<h3>Your account</h3>
<p>Delete account, in Settings › Account, deletes your account with its records, AI coach results and remaining sessions on our servers. The anonymous account the app created for you can be deleted the same way. This account’s videos, records and settings on this phone are deleted too. After removing the app, you can still ask us through <a href="../delete-account/">Delete your account and data</a>.</p>
<ul>
<li>Your data on our servers is deleted shortly after we receive the request.</li>
<li>To understand why people stop using the app, we keep usage data that can’t be traced to you for 2 years: match and practice figures, plan and usage counts and so on. We don’t keep names, notes, anything you typed, email addresses or IDs. If you sign up again, even with the same email address, you get a new account that isn’t linked to this data.</li>
<li>We keep a record that the account was deleted (only its number and the time of deletion, with no name or email address) for about 400 days. This stops data from being created again for the deleted account if a sync from another phone, or a renewal notice for a paid plan that wasn’t cancelled, arrives after the deletion.</li>
<li>A paid plan is not cancelled automatically. Cancel it in the App Store or Google Play.</li>
<li>To have your purchase records deleted from RevenueCat, please contact us.</li>
</ul>
<p>Deleting the app from your phone also removes what it stored there. Videos saved to your Photos app stay there.</p>'''),
        ('children', '10. Children', '''<p>Children should use the app with a parent’s or guardian’s consent. If you think a child’s information has been sent to us without that consent, please contact us and we will delete it once we have checked.</p>'''),
        ('changes', '11. Changes to this policy', '''<p>When we change this policy, we will post the update on this page. If a change significantly affects how your information is handled, we will also tell you in the app and ask you to agree again.</p>'''),
        ('contact', '12. Contact', '''<p>For questions about this policy, or to ask to see, correct or delete your information, please use the contact form.</p>
<div class="contact"><p>Quests Bay Pte. Ltd.<br>68 Circular Road, #02-01, Singapore 049422<br><a href="/en/apps/pickle-up/support/#contact">Contact form</a></p></div>'''),
    ],
}

# Questions on both the app page (its FAQ) and the support page, written once so that they read the same.
# A third item: pictures under the answer (build.py faq_figures).
SHARED_FAQ = {
    'ja': {
        'where': ('どこから撮ればいいですか？', 'コートの後ろの、なるべく高い位置がいちばんです。コートの四隅と、手前でサーブを待つ人が入るように、少し広めに映してください。斜めの角や横からでも、四隅が入っていれば撮れます。三脚やフェンスに付けるホルダーが便利です。', [{'file': 'placement/good.webp', 'w': 960, 'h': 640, 'alt': '良い例: コートの後ろの高い位置から、四隅と手前の2人の全身が入っている', 'caption': 'コートの四隅と、ラインの後ろでサーブを待つ人まで入っている', 'good': True, 'wide': True}, {'legend': [('corners', 'コートの四隅が入る'), ('players', '手前の2人の全身が入る')]}, {'file': 'placement/corner.webp', 'w': 640, 'h': 427, 'alt': '良い例: コートの斜めの角から撮った写真', 'caption': '斜めの角から。四隅が入っている', 'good': True}, {'file': 'placement/side.webp', 'w': 640, 'h': 427, 'alt': '良い例: コートの横から撮った写真', 'caption': '横から。両端のベースラインまで入っている', 'good': True}, {'file': 'placement/near-cut.webp', 'w': 640, 'h': 285, 'alt': '悪い例: 近すぎて手前の角が切れている写真', 'caption': '近すぎて、手前の角とサーブする人が切れている', 'good': False}, {'file': 'placement/far-cut.webp', 'w': 640, 'h': 285, 'alt': '悪い例: 下を向きすぎて奥のラインが切れている写真', 'caption': '下を向きすぎて、奥のラインが切れている', 'good': False}]),
        'videos': ('撮った動画はどこに保存されますか？', 'スマホの中の、アプリ専用の場所です。動画をサーバーに送ることはありません。アカウントに保存するのは、記録と解析の結果だけです。'),
        'accuracy': ('分析はどれくらい正確ですか？', 'スマホ1台の映像から求めているので、奥のコートの着地点や球の高さには誤差があります。判定に自信がない球は図に描かず、「判定不能」として数えます。'),
        'free': ('無料で使えますか？', 'はい。録画、スコアの自動カウントと読み上げ、ラリーの区切り、練習メニューと練習の記録は無料です。打球の分析は毎月60分まで、AI コーチは月2回まで無料で、プレミアムにすると打球の分析は無制限、AI コーチは月100回まで使えます。'),
        'devices': ('対応している機種は？', 'iPhone 版と Android 版を準備しています。公開したら、このサイトでお知らせします。'),
    },
    'en': {
        'where': ('Where do I put my phone?', 'Behind the court and as high as you can. Frame it a little wide, with all four corners and the server on your side in view. A corner or the side works too, as long as all four corners are in view. A tripod or a fence mount helps.', [{'file': 'placement/good.webp', 'w': 960, 'h': 640, 'alt': 'Good: from high behind the court, all four corners and both near players in view', 'caption': 'All four corners, and the players waiting to serve behind the baseline, in view', 'good': True, 'wide': True}, {'legend': [('corners', 'All four corners in view'), ('players', 'Near players fully in view')]}, {'file': 'placement/corner.webp', 'w': 640, 'h': 427, 'alt': 'Good: filmed from a corner of the court', 'caption': 'From a corner: all four corners in view', 'good': True}, {'file': 'placement/side.webp', 'w': 640, 'h': 427, 'alt': 'Good: filmed from the side of the court', 'caption': 'From the side: both baselines in view', 'good': True}, {'file': 'placement/near-cut.webp', 'w': 640, 'h': 285, 'alt': 'Bad: too close, the near corners cut off', 'caption': 'Too close: the near corners and the server are cut off', 'good': False}, {'file': 'placement/far-cut.webp', 'w': 640, 'h': 285, 'alt': 'Bad: tilted down, the far baseline cut off', 'caption': 'Tilted down: the far baseline is cut off', 'good': False}]),
        'videos': ('Where are my videos kept?', 'In the app’s own storage on your phone. Videos are never sent to our servers. Only your records and analysis results are saved to your account.'),
        'accuracy': ('How accurate is the analysis?', 'It is worked out from one phone’s video, so landings on the far side and ball heights are off by a little. Shots it cannot judge with confidence are not drawn; they are counted as unclear.'),
        'free': ('Is it free?', 'Yes. Recording, automatic scoring and calls, rally splitting, the drills and practice logs are free. Shot analysis is free for 60 minutes of video a month and the AI coach twice a month; Premium makes shot analysis unlimited and the AI coach available up to 100 times a month.'),
        'devices': ('Which phones does it run on?', 'iPhone and Android versions are on the way. We will post on this site when they are out.'),
    },
}

SUPPORT_GROUPS = {
    'ja': [
        ('はじめに', [
            SHARED_FAQ['ja']['devices'],
            ('ログインは必要ですか？', '要りません。AI コーチや購入、記録のバックアップを初めて使うとき、アプリが匿名のアカウントを自動で作ります。'),
        ]),
        ('撮影', [
            SHARED_FAQ['ja']['where'],
            ('前（ネット側）から撮れますか？', '打球がスマホに当たるおそれがあるため、後ろか横から撮ってください。分析はコートの後ろから撮った動画を前提にしています。'),
            ('試合か練習かを選ぶ必要はありますか？', 'ありません。撮った動画から自動で判定します。違っていたら、動画の画面で直せます。'),
            ('動画を写真アプリに保存できますか？', 'できます。動画の画面から、端末の写真に保存できます。'),
        ]),
        ('スコアと読み上げ', [
            ('スコアは自動で数えますか？', 'はい。録画した試合をラリーごとに区切り、スコアを数えます。試合中は、ラリーが終わるたびにスコアを読み上げます。'),
            ('読み上げは何語ですか？', '英語です。ピックルボールのコールは、どこのコートでも英語が基本のためです。'),
            ('声で点数を直せますか？', 'できます。録画中に、英語で言ってください。“Correction, four two” で点数を直し、“Undo” で1点戻し、“Switch sides” でコートを入れ替え、“What’s the score?” で今の点数を読み上げます。録画タブの「声で点数を直す」でオン・オフできます（使えない端末もあります）。声はスマホの中だけで聞き取り、サーバーには送りません。'),
            ('読み上げを止めたいときは？', '録画タブの「スコアを読み上げる」をオフにしてください。スコアは、読み上げなしでも数えます。'),
        ]),
        ('分析', [
            ('分析は、どこで行いますか？', 'すべてスマホの中で行います。骨格・ボール・ラリー・スコアの解析のために動画をサーバーに送ることはありません。'),
            SHARED_FAQ['ja']['accuracy'],
            ('自分の打球を出すには？', '試合の動画を開き、「自分」から、全員が映った場面で自分の四角をタップします。ラリーごとに打球を取り出し、分析タブに表示します。'),
            ('「判定不能」とは何ですか？', '着地点やイン・アウトを判断できるほど確かでない打球です。図には描かず、本数だけを数えます。'),
            ('ネットからの高さはどう測っていますか？', '映像から打球の軌道を立体で求め、ネットの真上を通った位置で、球の下端からネットの上端までの高さを出しています。ネットにかかった球は、ネットに当たった位置の高さをマイナスで表します。'),
            ('コートの位置がずれています', '動画の画面の「コートの位置」から、四隅の位置を直せます。直した位置で分析し直します。'),
            ('分析中にほかのアプリを開いても大丈夫ですか？', '大丈夫です。試合の分析はいったん止まり、アプリに戻ると続きから再開します。打球の分析などがアプリを離れている間に終わったときは、通知でお知らせします（設定 › 通知と振動でオン・オフできます）。'),
            ('AI コーチには何が送られますか？', '端末で計算した数値（打球・ラリー・スコアなど）だけです。動画や画像は送りません。'),
        ]),
        ('練習メニュー', [
            ('どんな練習メニューがありますか？', '練習タブの「練習メニュー」に、ディンク・ドロップ・ボレーなどの種類ごとのドリルがあります。それぞれレベルの低い順に並び、一人でできるもの・コートがなくてもできるもので絞り込めます。'),
            ('練習を記録できますか？', 'できます。「練習を記録」から、行ったドリルと練習した時間を記録できます。'),
        ]),
        ('アカウントとデータ', [
            ('機種変更したときは？', '記録と解析の結果は、アカウントにバックアップしています。前のスマホで、設定タブの「アカウントを作成／ログイン」からアカウントを作ってください。新しいスマホで同じアカウントにログインすると、記録が戻ります。動画のファイルは引き継がれないので、残したい動画は写真アプリに保存してください。'),
            SHARED_FAQ['ja']['videos'],
            ('スマホの容量を空けたい', '設定 › プライバシーとデータ › ストレージの「容量を空ける」で、大きい動画や古い動画をまとめて削除できます。分析のある動画は、動画のファイルだけを消して、分析と記録を残します。'),
            ('動画を削除するには？', '動画の画面から1本ずつ削除できます。分析タブの一覧やフォルダの「選択」で、まとめて削除もできます。分析のある動画は、動画を削除しても分析の結果が残ります。'),
            ('フォルダを削除すると、中の動画も消えますか？', '選べます。「フォルダだけ削除（動画は残す）」なら、中の動画は残ります。「フォルダと中の動画を削除」なら、動画も削除します。'),
            ('アカウントを削除するには？', '設定 › アカウントの「アカウントを削除」を使ってください（アカウントを作っていないときは、設定 › プライバシーとデータのいちばん下にあります）。サーバーの記録も削除します。アプリを削除したあとでも、このページの上にある「アカウントとデータの削除」のページから申し込めます。有料プランは自動では解約されないので、App Store または Google Play で解約してください。'),
            ('使い方の統計を止めたい', '設定 › プライバシーとデータの「使い方の統計を送る」をオフにしてください。送るのは、機能ごとの1日の利用回数などの匿名の数だけです。個人を特定できる情報は送りません。'),
            ('共有する動画の顔をぼかせますか？', 'はい。共有するときは、ほかの人の顔に自動でぼかしが入ります。自分の顔もぼかしたいときは、設定 › プライバシーとデータの「自分の顔もぼかす」をオンにしてください。小さく映った人など、ぼかされないことがあるので、共有の前にご確認ください。'),
        ]),
        ('プランと購入', [
            SHARED_FAQ['ja']['free'],
            ('プレミアムでは何ができますか？', '打球の分析を何本でも見られます。AI コーチは月100回まで使えます。月額と年額から選べます。'),
            ('購入した内容を、新しいスマホで使うには？', '同じアカウントでログインしてください。設定 › プランの「購入を復元」でも、以前に購入したプランを使えるようにできます。'),
            ('解約するには？', '設定 › プランの「サブスクリプションを管理・解約」から、App Store または Google Play で解約できます。アカウントを削除しても、自動では解約されません。'),
        ]),
    ],
    'en': [
        ('Getting started', [
            SHARED_FAQ['en']['devices'],
            ('Do I need to sign in?', 'No. The first time you use the AI coach, buy something or back up your records, the app creates an anonymous account for you.'),
        ]),
        ('Filming', [
            SHARED_FAQ['en']['where'],
            ('Can I film from the front, by the net?', 'Please film from behind or from the side: a shot could hit your phone. The analysis expects video taken from behind the court.'),
            ('Do I need to say whether it’s a match or practice?', 'No. The app works it out from the video. If it gets it wrong, you can change it on the video’s screen.'),
            ('Can I save a video to my Photos app?', 'Yes. Save it to your phone’s photos from the video’s screen.'),
        ]),
        ('Score and calls', [
            ('Does the app keep the score?', 'Yes. It splits your recorded match into rallies and keeps the score. During a match, it calls the score after each rally.'),
            ('What language are the calls in?', 'English, as pickleball calls are in English on any court.'),
            ('Can I fix the score by voice?', 'Yes. Say these in English while recording: “Correction, four two” fixes the score, “Undo” takes back the last point, “Switch sides” swaps ends and “What’s the score?” reads out the score. Turn it on or off with Fix the score by voice in the Record tab (not every phone supports it). Your voice is heard on your phone only and never sent to our servers.'),
            ('How do I turn the calls off?', 'Turn off Call the score aloud in the Record tab. The score is still kept without them.'),
        ]),
        ('Analysis', [
            ('Where are my videos analysed?', 'On your phone. Your videos are never uploaded to analyse skeletons, the ball, rallies or the score.'),
            SHARED_FAQ['en']['accuracy'],
            ('How do I see my own shots?', 'Open the match’s video, choose You, and tap your box in a frame where everyone is in view. Your shots are found rally by rally and shown in the Insights tab.'),
            ('What does “Unclear” mean?', 'A shot whose landing, or whether it was in or out, can’t be judged with enough certainty. It is counted but not drawn.'),
            ('How is the height over the net measured?', 'The shot’s flight is worked out in 3D from the video. Where it passes over the net, we measure from the bottom of the ball to the top of the net. For a ball that hits the net, the height where it met the net is shown as a negative number.'),
            ('The court is in the wrong place', 'Open Court position on the video’s screen and move the corners. The video is analysed again with the corrected court.'),
            ('Can I switch to another app while a video is analysed?', 'Yes. A match’s analysis pauses and picks up again when you come back. If an analysis finishes while you are away, a notification tells you (turn it on or off under Settings › Notifications and vibration).'),
            ('What does the AI coach send?', 'Only numbers worked out on your phone (your shots, rallies, score and so on). No videos or images are sent.'),
        ]),
        ('Practice', [
            ('What drills are there?', 'Drills in the Practice tab are grouped by type, such as dinks, drops and volleys, easiest first. You can show only the ones you can do on your own or without a court.'),
            ('Can I log my practice?', 'Yes. Use Log practice to record the drills you did and for how long.'),
        ]),
        ('Account and data', [
            ('What happens when I change phones?', 'Your records and analysis results are backed up to your account. On your old phone, create an account with Create account / Sign in in the Settings tab. Sign in with it on your new phone and your records come back. Video files don’t move across, so save the ones you want to keep to your Photos app.'),
            SHARED_FAQ['en']['videos'],
            ('How do I free up space?', 'Use Free up space in Settings › Privacy and data › Storage to delete large or old videos in one go. Videos with analysis lose only the video file; their analysis and records stay.'),
            ('How do I delete videos?', 'Delete one from its screen, or tap Select in the Insights tab’s list or in a folder to delete several at once. For a video with analysis, the analysis stays after the video is deleted.'),
            ('Does deleting a folder delete its videos?', 'You choose. Delete folder only (keep videos) leaves the videos. Deleting the folder and its videos removes them too.'),
            ('How do I delete my account?', 'Use Delete account in Settings › Account (if you haven’t created an account, it is at the bottom of Settings › Privacy and data). Your records on our servers are deleted too. After removing the app, you can still ask us through “Delete your account and data” at the top of this page. A paid plan isn’t cancelled automatically, so cancel it in the App Store or Google Play.'),
            ('How do I stop usage statistics?', 'Turn off Send usage statistics in Settings › Privacy and data. Only anonymous counts are sent, such as how many times a day each feature is used. Nothing that identifies you is sent.'),
            ('Can I blur faces in videos I share?', 'Yes. When you share, other people’s faces are blurred automatically. To blur your own face too, turn on Blur my face too in Settings › Privacy and data. Some faces, such as people far away, may not be blurred, so please check before you share.'),
        ]),
        ('Plans and purchases', [
            SHARED_FAQ['en']['free'],
            ('What does Premium add?', 'Shot analysis for every video, and the AI coach up to 100 times a month. Choose monthly or yearly.'),
            ('How do I use my purchases on a new phone?', 'Sign in with the same account. You can also use Restore purchases in Settings › Plan to bring back a plan you bought before.'),
            ('How do I cancel?', 'Use Manage or cancel subscription in Settings › Plan to cancel in the App Store or Google Play. Deleting your account doesn’t cancel it.'),
        ]),
    ],
}


# The app's terms of use (2026-11-28 draft, to be reviewed before publishing). The website's own /terms/
# covers the website; these cover the app, including what Apple asks of an app's own licence agreement
# (Apple's "minimum terms": the store, support, warranty, claims, third parties, Apple as a beneficiary).
TERMS_UPDATED = {'ja': '2026年11月28日', 'en': 'November 28, 2026'}

TERMS_LEAD = {
    'ja': 'この利用規約（以下「本規約」）は、Quests Bay Pte. Ltd.（以下「当社」）が提供するスマートフォン向けアプリ「Pickle Up」（以下「本アプリ」）の利用条件を定めるものです。本アプリを利用するには、本規約と<a href="../privacy/">プライバシーポリシー</a>に同意していただく必要があります。',
    'en': 'These terms of use (“the terms”) set out the conditions for using Pickle Up, the smartphone app provided by Quests Bay Pte. Ltd. (“we”, “us”). To use the app, you need to agree to these terms and to the <a href="../privacy/">privacy policy</a>.',
}

TERMS_SECTIONS = {
    'ja': [
        ('agreement', '1. 規約への同意', '''<p>本アプリを利用した時点で、本規約に同意したものとみなします。未成年の方は、親権者など法定代理人の同意を得てから利用してください。</p>
<p>本アプリを App Store または Google Play から入手した場合は、本規約に加えて、それぞれのストアの利用条件も適用されます。</p>'''),
        ('service', '2. 本アプリの内容', '''<p>本アプリは、ピックルボールの試合や練習を撮った動画から、スコアの自動カウントと読み上げ、ラリーの区切り、打球の分析などを行い、AI コーチの助言を表示するアプリです。</p>
<p>撮った動画はお使いのスマートフォンの中だけに保存し、解析もスマートフォンの中で行います。情報の取り扱いは<a href="../privacy/">プライバシーポリシー</a>に定めます。</p>'''),
        ('license', '3. 利用の許諾', '''<p>当社は、本規約に従うことを条件に、ご自身が所有または管理するスマートフォンで、個人的かつ非商用の目的で本アプリを利用する、譲渡できない非独占的な権利を許諾します。ただし、コーチが受講者の動画を解析するなど、本アプリの機能の範囲での利用はこの限りではありません。</p>'''),
        ('account', '4. アカウント', '''<p>AI コーチ、購入、記録のバックアップなどを初めて使うとき、本アプリが匿名のアカウントを自動で作ります。メールアドレスなどで任意にアカウントを作ることもできます。</p>
<p>アカウントとログインの手段は、ご自身の責任で管理してください。アカウントは、設定 › アカウントの「アカウントを削除」からいつでも削除できます。削除すると、アカウントに保存した記録は元に戻せません。</p>'''),
        ('premium', '5. 有料プラン（Pickle Up プレミアム）', '''<ul>
<li>有料プランは、App Store または Google Play のアプリ内課金（自動更新のサブスクリプション）として、各ストアを通じて購入します。代金はストアのアカウントに請求されます。</li>
<li>料金と期間（月額・年額）は、購入の画面に表示します。</li>
<li>サブスクリプションは、期間の終わりの24時間前までに解約しないかぎり、同じ条件で自動的に更新されます。解約と自動更新の停止は、各ストアのアカウントの設定から行えます。アプリを削除しても解約にはなりません。</li>
<li>解約しても、支払い済みの期間の終わりまでは有料プランを使えます。期間の途中での解約による日割りの返金はありません。</li>
<li>返金は、各ストアの規定に従ってストアが判断します。当社は返金の手続きを行えません。</li>
<li>無料プランの利用回数や、有料プランの内容は、変わることがあります。有料プランの内容を利用者に不利に変えるときは、事前にお知らせします。</li>
</ul>'''),
        ('ai', '6. AI コーチと解析の結果', '''<p>スコア、ラリーの区切り、打球の位置、AI コーチの助言などは、動画や数値から自動で推定したもので、正確さや完全さを保証するものではありません。撮る位置や明るさなどによって、結果が外れることがあります。</p>
<p>AI コーチの助言は、上達の参考となる一般的な情報です。医療、けがの予防・治療、安全に関する専門的な助言ではありません。体の不調や痛みがあるときは、運動をやめ、専門家に相談してください。練習や試合は、ご自身の判断と責任で、安全に配慮して行ってください。</p>'''),
        ('recording', '7. 撮影について', '''<p>他の人が映る動画を撮るときは、その人の同意を得て、施設や大会の決まりに従ってください。撮った動画や書き出したハイライトを共有するときは、映っている人の権利（肖像権やプライバシー）を尊重してください。撮影と共有によって生じた問題は、撮影・共有した方の責任で解決していただきます。</p>'''),
        ('prohibited', '8. 禁止事項', '''<p>本アプリの利用にあたり、次のことをしてはなりません。</p>
<ul>
<li>法令や公序良俗に反すること、他人の権利（著作権、肖像権、プライバシーなど）を侵害すること</li>
<li>本アプリやサーバーに不正にアクセスすること、過度の負荷をかけること、利用回数などの制限を不正に避けること</li>
<li>本アプリを複製、改変、逆アセンブル、リバースエンジニアリングすること（法令で認められる場合を除きます）</li>
<li>本アプリを再販売、貸与、配布すること</li>
<li>その他、当社が不適切と合理的に判断すること</li>
</ul>'''),
        ('ip', '9. 知的財産権', '''<p>本アプリとその内容（プログラム、デザイン、文章、音声、画像など）に関する知的財産権は、当社または正当な権利者に帰属します。ご自身で撮った動画や入力した記録の権利は、ご自身に帰属します。</p>'''),
        ('changes-service', '10. 本アプリの変更・停止・終了', '''<p>当社は、本アプリの機能を変更し、または保守や障害のために一時的に停止することがあります。本アプリの提供を終了するときは、相当の期間をおいて事前にお知らせします。</p>'''),
        ('disclaimer', '11. 免責と責任の制限', '''<p>本アプリは現状のまま提供します。当社は、適用される法令で認められる範囲で、本アプリが特定の目的に適うこと、不具合がないこと、常に使えることを保証しません。</p>
<p>当社の責任は、当社の故意または重大な過失による場合を除き、適用される法令で認められる範囲で、その原因となった有料プランについて利用者が直近12か月に支払った金額を上限とします。ただし、お住まいの国の消費者保護の法令で、この制限が認められない場合は、その法令に従います。</p>'''),
        ('changes-terms', '12. 規約の変更', '''<p>当社は、必要に応じて本規約を変更することがあります。重要な変更をするときは、本アプリやウェブサイトで事前にお知らせし、本アプリで改めて同意をお願いすることがあります。変更後に本アプリを利用した場合は、変更後の規約に同意したものとみなします。</p>'''),
        ('law', '13. 準拠法と管轄', '''<p>本規約はシンガポール法に準拠します。本規約または本アプリに関する紛争は、シンガポールの裁判所を専属的合意管轄裁判所とします。ただし、お住まいの国の消費者保護の法令の強行規定が適用される場合は、その規定に従います。</p>'''),
        ('apple', '14. App Store から入手した場合の条件', '''<p>本アプリを Apple の App Store から入手した場合は、次の条件も適用されます。</p>
<ul>
<li>本規約は利用者と当社との間のものであり、Apple Inc.（以下「Apple」）との間のものではありません。本アプリとその内容の責任は、Apple ではなく当社が負います。</li>
<li>本アプリの利用の許諾は、App Store の利用規約の「使用規則」に従い、利用者が所有または管理する Apple ブランドの製品での利用に限られます。</li>
<li>本アプリの保守とサポートは当社が行います。Apple はこれらの義務を負いません。</li>
<li>本アプリが保証に適合しない場合は、Apple に通知すれば、Apple は購入代金（ある場合）を返金します。それ以外に、適用される法令で認められる範囲で、Apple は本アプリに関する保証の義務を負いません。</li>
<li>本アプリに関する請求（製造物責任、法令や規制への不適合、消費者保護の法令に基づく請求などを含みます）への対応は、Apple ではなく当社が行います。</li>
<li>本アプリが第三者の知的財産権を侵害するとの請求があった場合、その調査、防御、和解、解決は、Apple ではなく当社が行います。</li>
<li>利用者は、米国政府の禁輸国にいないこと、米国政府の取引禁止の対象者でないことを表明します。</li>
<li>本アプリの利用には、通信事業者などの第三者の利用条件も適用されることがあります。</li>
<li>Apple と Apple の子会社は本規約の第三受益者であり、利用者が本規約に同意した時点で、Apple は第三受益者として利用者に対して本規約を行使する権利を持ちます。</li>
</ul>'''),
        ('contact', '15. お問い合わせ', '''<p>本規約や本アプリについてのお問い合わせは、<a href="../support/#contact">サポートのお問い合わせフォーム</a>からご連絡ください。</p>
<div class="contact"><p><strong>Quests Bay Pte. Ltd.</strong><br>68 Circular Road, #02-01, Singapore 049422（シンガポール）</p></div>'''),
    ],
    'en': [
        ('agreement', '1. Agreeing to the terms', '''<p>By using the app, you agree to these terms. If you are a minor, use the app only with the consent of a parent or guardian.</p>
<p>If you got the app from the App Store or Google Play, that store’s terms apply too.</p>'''),
        ('service', '2. What the app does', '''<p>The app keeps and calls the score, cuts your pickleball games and practice into rallies, analyses your shots from the videos you film, and shows advice from an AI coach.</p>
<p>Your videos are stored only on your phone, and they are analysed on your phone. How we handle information is set out in the <a href="../privacy/">privacy policy</a>.</p>'''),
        ('license', '3. Your licence to use the app', '''<p>Subject to these terms, we grant you a non-transferable, non-exclusive right to use the app on phones you own or control, for personal, non-commercial purposes. Using the app’s features as intended, such as a coach analysing a student’s videos, is allowed.</p>'''),
        ('account', '4. Your account', '''<p>When you first use a feature that needs our servers (the AI coach, purchases, backing up your records), the app creates an anonymous account for you. You can also create an account with your email address or another sign-in method.</p>
<p>You are responsible for keeping your account and sign-in methods safe. You can delete your account at any time from Settings › Account › Delete account. Records saved to a deleted account cannot be recovered.</p>'''),
        ('premium', '5. Paid plan (Pickle Up Premium)', '''<ul>
<li>The paid plan is an auto-renewing subscription bought in the app through the App Store or Google Play, and charged to your store account.</li>
<li>The price and period (monthly or yearly) are shown on the purchase screen.</li>
<li>The subscription renews automatically on the same terms unless you cancel at least 24 hours before the end of the current period. You can cancel and turn off auto-renewal in your store account settings. Deleting the app does not cancel the subscription.</li>
<li>After you cancel, you keep the paid plan until the end of the period you have paid for. There are no partial refunds for cancelling mid-period.</li>
<li>Refunds are decided by the store under its own rules; we cannot process them.</li>
<li>Free-plan limits and what the paid plan includes may change. We will tell you in advance before changing the paid plan in a way that is worse for you.</li>
</ul>'''),
        ('ai', '6. The AI coach and analysis results', '''<p>Scores, rally cuts, shot positions and the AI coach’s advice are estimated automatically from videos and numbers, and we do not guarantee that they are accurate or complete. Where you film from, the light and other conditions can make them wrong.</p>
<p>The AI coach’s advice is general information to help you improve. It is not medical, injury-prevention, treatment or safety advice. If you feel unwell or in pain, stop and talk to a professional. You play and practise at your own judgement and risk; please take care of your safety.</p>'''),
        ('recording', '7. Filming', '''<p>When other people appear in your videos, get their consent and follow the rules of the venue or event. When you share videos or exported highlights, respect the rights of the people in them (their image and privacy). You are responsible for resolving any issue that comes from what you film or share.</p>'''),
        ('prohibited', '8. Things you must not do', '''<ul>
<li>Break the law, or infringe anyone’s rights (copyright, image rights, privacy and so on)</li>
<li>Access the app or our servers without permission, overload them, or get around usage limits</li>
<li>Copy, modify, disassemble or reverse engineer the app, except where the law allows it</li>
<li>Resell, rent out or distribute the app</li>
<li>Anything else we reasonably consider inappropriate</li>
</ul>'''),
        ('ip', '9. Intellectual property', '''<p>The app and its content (software, design, text, audio, images and so on) belong to us or to their rightful owners. The videos you film and the records you enter belong to you.</p>'''),
        ('changes-service', '10. Changes to the app, and ending it', '''<p>We may change the app’s features, or pause it for maintenance or because of a fault. If we stop providing the app, we will tell you a reasonable time in advance.</p>'''),
        ('disclaimer', '11. Disclaimer and limits on our liability', '''<p>The app is provided as is. To the extent the law allows, we do not guarantee that it is fit for any particular purpose, free of faults or always available.</p>
<p>Except where we acted intentionally or with gross negligence, and to the extent the law allows, our liability is limited to the amount you paid for the paid plan concerned in the 12 months before the claim. If the consumer protection laws of your country do not allow this limit, those laws apply.</p>'''),
        ('changes-terms', '12. Changes to the terms', '''<p>We may change these terms when needed. Before an important change, we will tell you in the app or on our website, and we may ask you to agree again in the app. If you keep using the app after a change, you agree to the changed terms.</p>'''),
        ('law', '13. Governing law and jurisdiction', '''<p>These terms are governed by the laws of Singapore, and the courts of Singapore have exclusive jurisdiction over any dispute about them or the app. Mandatory consumer protection laws of your country still apply where they do.</p>'''),
        ('apple', '14. If you got the app from the App Store', '''<p>If you got the app from Apple’s App Store, the following also apply.</p>
<ul>
<li>These terms are between you and us, not Apple Inc. (“Apple”). We, not Apple, are responsible for the app and its content.</li>
<li>Your licence to use the app is limited to Apple-branded products that you own or control, as permitted by the Usage Rules in the App Store Terms of Service.</li>
<li>We are responsible for maintaining and supporting the app. Apple has no obligation to do so.</li>
<li>If the app fails to conform to any warranty, you may notify Apple, and Apple will refund the purchase price (if any). To the extent the law allows, Apple has no other warranty obligation for the app.</li>
<li>We, not Apple, are responsible for addressing any claims about the app, including product liability claims, claims that the app fails to meet legal or regulatory requirements, and claims under consumer protection laws.</li>
<li>If anyone claims that the app infringes their intellectual property rights, we, not Apple, are responsible for investigating, defending, settling and discharging that claim.</li>
<li>You confirm that you are not in a country subject to a U.S. Government embargo, and that you are not on any U.S. Government list of prohibited or restricted parties.</li>
<li>Third-party terms, such as your mobile carrier’s, may apply when you use the app.</li>
<li>Apple and its subsidiaries are third-party beneficiaries of these terms, and once you accept them, Apple has the right to enforce them against you as a third-party beneficiary.</li>
</ul>'''),
        ('contact', '15. Contact', '''<p>For questions about these terms or the app, use the <a href="../support/#contact">contact form on the support page</a>.</p>
<div class="contact"><p><strong>Quests Bay Pte. Ltd.</strong><br>68 Circular Road, #02-01, Singapore 049422</p></div>'''),
    ],
}

# Deleting the account and its data, also from outside the app (Google Play's account deletion URL: the
# web page where people can ask for their account and data to be deleted, even after removing the app).
DELETE_UPDATED = {'ja': '2026年11月28日', 'en': 'November 28, 2026'}

DELETE_LEAD = {
    'ja': 'Pickle Up（提供: Quests Bay Pte. Ltd.）のアカウントと、そのデータを削除する方法です。アプリから削除できるほか、アプリを削除したあとでも、このページから削除をお申し込みいただけます。',
    'en': 'How to delete your Pickle Up account (by Quests Bay Pte. Ltd.) and its data. You can delete it in the app, or ask us here, even after you have removed the app.',
}

DELETE_SECTIONS = {
    'ja': [
        ('in-app', '1. アプリから削除する（すぐに削除されます）', '''<ol>
<li>Pickle Up を開き、設定 › アカウントを開きます。</li>
<li>「アカウントを削除」を選び、確認の画面で削除します。</li>
</ol>
<p>アカウントと、サーバーに保存した記録・AI コーチの結果・残りの回数を削除します。この端末に入っていた、そのアカウントの動画・記録・設定も削除します。ログインせずに使っていた場合（アプリが自動で作った匿名のアカウント）も、同じ手順で削除できます。</p>'''),
        ('request', '2. アプリを削除したあとに申し込む', '''<p>アプリを削除してしまった場合や、アプリを開けない場合は、<a href="../support/#contact">サポートページのお問い合わせフォーム</a>で「アカウントとデータ」を選び、「アカウントの削除を希望」と書いてお送りください。ご本人の確認のため、次のどれかを書いてください。</p>
<ul>
<li>アカウントに登録したメールアドレス</li>
<li>Apple または Google でログインしていた場合は、その Apple ID または Google アカウントのメールアドレス</li>
</ul>
<p>確認ができ次第、通常 30 日以内に削除し、メールでお知らせします。</p>
<p>ログインせずに使っていた場合（匿名のアカウント）は、どなたのアカウントかを確かめる手段がないため、このページからは削除できません。アプリを入れ直してもそのアカウントには戻れません。匿名のアカウントのデータは、名前やメールアドレスを含みません。動画のファイルはサーバーに送っていません。</p>'''),
        ('what', '3. 削除されるデータと、残るデータ', '''<div class="table-wrap"><table>
<tr><th>すぐに削除するもの</th><td>アカウント、記録のバックアップ（動画の情報、解析の結果、試合と練習の記録など）、プロフィール、AI コーチの答え、AI コーチの利用回数、プランの状態</td></tr>
<tr><th>一定の期間だけ残るもの</th><td>
<ul>
<li>障害に備えたバックアップに含まれる分は、最長 35 日で消えます</li>
<li>アプリをやめる理由を分析するため、誰のものか分からない形にした利用データ（試合と練習の数値、プランとアプリの利用回数）を 2 年<br>※ 名前、メモ、入力した文章、メールアドレス、ID は残りません</li>
</ul></td></tr>
<tr><th>削除しないもの</th><td>端末の写真アプリに保存した動画。購入の記録（RevenueCat 社が管理）は、お問い合わせいただければ削除を依頼します。</td></tr>
</table></div>
<p>有料プランは、アカウントを削除しても自動では解約されません。App Store または Google Play で解約してください。</p>
<p>詳しくは<a href="../privacy/#delete">プライバシーポリシーの9章</a>をご覧ください。</p>'''),
    ],
    'en': [
        ('in-app', '1. Delete it in the app (deleted at once)', '''<ol>
<li>Open Pickle Up and go to Settings › Account.</li>
<li>Choose Delete account and confirm.</li>
</ol>
<p>This deletes your account and the records, AI coach results and remaining sessions on our servers, and this account’s videos, records and settings on the phone. If you used the app without signing in (the anonymous account the app made for you), you can delete it the same way.</p>'''),
        ('request', '2. Ask us after removing the app', '''<p>If you have removed the app or can’t open it, use the <a href="../support/#contact">contact form on the support page</a>, choose “Account and data” and ask for your account to be deleted. So that we can check it’s you, include one of these:</p>
<ul>
<li>the email address of your account</li>
<li>if you signed in with Apple or Google, the email address of that Apple ID or Google account</li>
</ul>
<p>Once we have checked, we delete it, usually within 30 days, and let you know by email.</p>
<p>If you used the app without signing in (an anonymous account), we have no way to tell whose account it is, so it can’t be deleted from this page, and reinstalling the app doesn’t bring you back to it. Anonymous accounts hold no name or email address, and video files are never sent to our servers.</p>'''),
        ('what', '3. What is deleted and what is kept', '''<div class="table-wrap"><table>
<tr><th>Deleted at once</th><td>Your account, record backups (video details, analysis results, match and practice records and so on), profile, AI coach answers, AI coach usage and plan status</td></tr>
<tr><th>Kept for a while</th><td>
<ul>
<li>Copies in our disaster-recovery backups, which are gone within 35 days</li>
<li>Usage data that can’t be traced to you (match and practice figures, plan and app usage counts), for 2 years, to analyse why people stop using the app.<br>* No names, notes, anything you typed, email addresses or IDs are kept</li>
</ul></td></tr>
<tr><th>Not deleted</th><td>Videos you saved to your Photos app. For purchase records (kept by RevenueCat), contact us and we will ask for them to be deleted.</td></tr>
</table></div>
<p>A paid plan is not cancelled when you delete your account. Cancel it in the App Store or Google Play.</p>
<p>For more, see <a href="../privacy/#delete">section 9 of the privacy policy</a>.</p>'''),
    ],
}
