# The Pickle Up pages' text and settings (build.py turns them into /ja|en/apps/pickle-up/...).
# The privacy policy and the support FAQ are in pickle_up_legal.py.
# Store links: None until the app is out; the badge then shows without a link and "coming soon" beside it.
import pickle_up_legal as legal

SLUG = 'pickle-up'
NAME = 'Pickle Up'
STORES = {
    # e.g. 'https://apps.apple.com/app/id0000000000'
    'appStore': 'https://apps.apple.com/app/id6840292086',
    # No hl=: Google Play shows the page in the reader's own language.
    'googlePlay': 'https://play.google.com/store/apps/details?id=com.it.quests.pickleup',
}
UPDATED = legal.UPDATED
TERMS_UPDATED = legal.TERMS_UPDATED
DELETE_UPDATED = legal.DELETE_UPDATED

# Screens (images/apps/pickle-up/screens/<name>-<lang>.webp), each 900 x 2000, shown at 300 px wide. Taken from
# the app's sample match (made-up data, nobody real in it) and its Practice tab, in each language.
SCREEN_SIZE = (900, 2000)

# The contact form at the end of the support page (#contact): the kinds of question, in the order shown.
CONTACT_TOPICS = ('bug', 'howto', 'plan', 'account', 'idea', 'other')

JA = {
    'lang': 'ja',
    'title': 'Pickle Up | 撮るだけで次の試合が変わる。ピックルボールAIコーチ',
    'description': 'コートの後ろにスマホを置いて試合をすると、スコアを数えて読み上げ、あなたが打った球を1本ずつコートに描きます。ドロップは入っているのにボレーはネット、といった傾向が数字で分かり、AI コーチが次に練習することを教えます。',
    'nav': {'video': '紹介動画', 'features': '機能', 'how': '使い方', 'pricing': '料金', 'privacy': 'プライバシー', 'faq': 'よくある質問', 'support': 'サポート', 'download': 'ダウンロード', 'menu': 'メニュー', 'menuOpen': 'メニューを開く', 'menuClose': 'メニューを閉じる'},
    'langSwitch': '言語を切り替える',
    'soon': '近日公開',
    'free': '無料ではじめられます',
    'qr': {'title': 'スマホで Pickle Up を入手', 'hint': 'カメラで読み取ると、ストアが開きます', 'open': 'QR コードを大きく表示', 'close': '閉じる'},
    'soonOne': {'appStore': 'iPhone 版は近日公開', 'googlePlay': 'Android 版は近日公開'},
    'storeAlt': {'appStore': 'App Store からダウンロード', 'googlePlay': 'Google Play で手に入れよう'},
    'carousel': {'prev': '前の画面', 'next': '次の画面', 'slide': '{n}枚目'},
    # The name on each screen's button under the phone: short enough that a feature's buttons fit one line on a phone.
    'tabs': {
        '3d-me': '全打球', 'drop-stats': 'ドロップ', 'out-stats': 'アウト', 'flat-opp-dink': '相手の球',
        'flow': '得点の流れ', 'outcomes': '決まり方', 'rallies': '各ラリー',
        'position': '立ち位置', 'partner': 'ペアの並び',
        'coach': 'AIコーチ', 'rewatch': '見直し', 'drill': 'ドリル', 'practice': '練習',
        'recording': 'スコア', 'watch-score': 'Watch', 'recording-settings': '設定', 'voice-commands': '声で操作',
    },
    'hero': {
        'title': ['撮るだけで', '次の試合が変わる'],
        'lead': '失点したショットが分かれば、意識と練習が変わる。撮影動画から自分の得意や苦手を見つけ、次の練習に役立てることができます。',
        'screen': '3d-all',
        'screenAlt': 'サンプルの試合の画面。70本の打球の軌道を立体のコートに描き、アウトとネットのミスをオレンジの×で表示している。イン率86%',
        # Beside the phone (decorative: the same numbers as its screen).
        'stats': [('イン率（ドロップ）', '86%'), ('ネットの上の高さ（中央値）', '約15 cm'), ('ミスの内訳', ('ネット', 5), ('アウト', 3))],
    },
    # The overview video (YouTube, the one on Google Play), between the hero and the features. One way to open it.
    'video': {
        'title': '紹介動画',
        'youtube': 'L5ggYsBDjXY',
        'name': 'Pickle Up の紹介',
        'description': 'ピックルボールの試合を撮るだけで分析するアプリ Pickle Up の紹介動画。打球の分析、AIコーチとポジション、ラリーとスコアのコール。',
        'length': '1:18', 'duration': 'PT1M18S', 'uploaded': '2026-12-23',
        'play': '動画を再生', 'close': '閉じる',
    },
    'features': {
        'title': '機能',
        # Each feature's 'nav' is its button in the row under the title, and its number shows above its heading.
        'count': '{n} / {total}',
        'items': [
            {
                'id': 'shots', 'nav': '打球',
                'title': '打った球を|コート上に描いて分析',
                'body': '打球の軌道と着地点を、1本ずつコートに描きます。ショットの種類ごとに、得意な球と失点につながる球が数字で分かります。パートナーや相手の球にも切り替えられます。',
                'slides': [
                    ('3d-me', '自分を選んだ立体の画面。70本の打球の軌道を立体のコートに描き、球種・バウンド・結果で絞り込める'),
                    ('drop-stats', 'ドロップだけを横から見た立体の画面と分析。7本の山の頂点が自陣側にあり、イン86%、キッチンに届いた割合100%、ネットからの高さ約20cm、頂点が自陣側の割合100%'),
                    ('out-stats', 'アウトした10本だけを表示した画面と分析。ネットにかかった球の高さ、打球の速さ、ボレーの割合'),
                    ('flat-opp-dink', '相手②のディンク38本だけを上から見たコートに描いた画面。ほとんどがネットを越えてこちらのキッチンに落ち、ミスはオレンジの×で表示されている'),
                ],
            },
            {
                'id': 'rallies', 'nav': 'ラリー',
                'title': 'ラリーを|1本ずつ振り返る',
                'body': 'ラリーごとに、どちらのサーブで、どう終わったか、自分の打球のインとアウトまで分かります。どのショットで点を取り、どこで失ったかもひと目で分かります。',
                'slides': [
                    ('flow', '試合のあとの得点の流れのグラフ。11対8で勝ち、42ラリー・19分'),
                    ('outcomes', 'ラリーの決まり方の画面。取ったラリー23本と失ったラリー19本を、ミスと決め球に分けた棒グラフ'),
                    ('rallies', 'ラリーごとの分析の画面。6–5 のサイドアウトのラリーを開くと、サーブ・終わり方・自分の打球のインとアウト・最後の球・ポジション・キッチンに着いた打数・ペアの間隔が分かる'),
                ],
            },
            {
                'id': 'position', 'nav': 'ポジション',
                'title': 'ポジションを|振り返る',
                'body': 'キッチンラインに出られているか、パートナーとどう並んでいたかを、コートの図と数字で振り返れます。',
                'slides': [
                    ('position', 'ポジションの画面。ラリー中に立っていた場所を色の濃さで表示し、キッチンライン際は54%'),
                    ('partner', 'パートナーとの連携の画面。2人の並び方をコートの図で示し、横の間隔の中央値は2.91m'),
                ],
            },
            {
                'id': 'coach', 'nav': 'AIコーチ',
                'title': '苦手を得意に||AI コーチが|練習内容をアドバイス',
                'body': '試合の数字から、良かったところと次に直すことを AI コーチが提案。あなたのレベルに合うドリルもすぐに見つかります。',
                'slides': [
                    ('coach', 'AI コーチのアドバイスの例。試合のまとめ、良かった点3つ、改善点'),
                    ('rewatch', '見直したいラリー3本と、おすすめの練習メニュー3つ'),
                    ('drill', 'ドリル「3か所に打ち分けるディンク」の画面。相手のキッチンの左・真ん中・右へ順番に打ち分けるコートの図と、レベル3.0〜4.0の表示'),
                    ('practice', '練習タブ。レベルに合わせたおすすめと、ショットごとの練習メニュー'),
                ],
            },
            {
                'id': 'score', 'nav': 'スコア',
                'title': 'スコアはアプリが数えて|自動音声でコール',
                'body': 'ラリーが終わるたびに、アプリがスコアを音声でコール。数え間違いを気にせず、プレーに集中できます。Apple Watch なら、スコアとどちらのサーブかを手元でひと目で確認できます。',
                # A small note under the text: answers "what if the count is wrong?" (the third screen shows how).
                'note': '※ スコアがずれたときは、声か Apple Watch で直せます。',
                # Heard on the page: the call the first screen shows (10-7, match point), in the app's own English voice.
                'audio': {'src': 'score-call-en.mp3', 'label': 'スコア読み上げの例を聞く'},
                'slides': [
                    ('recording', '試合を録画している画面。コート全体と4人が映った映像の上に 10-7 のスコアが出ていて、上の読み上げはオン'),
                    ('watch-score', 'Apple Watch のスコアの画面。相手 7、自分 10 で、自分たちの側にサーブの印'),
                    ('recording-settings', '録画中に開いた試合の設定。読み上げ・声で点数を直す・形式・何点マッチ・デュース・得点方式を、録画を続けたまま変えられる'),
                    ('voice-commands', '録画中に使える声の操作。「Correction, 4-2」で点数を直し、「Undo」で1点戻す'),
                ],
            },
        ],
    },
    'how': {
        'title': '使い方',
        'steps': [
            ('コートの後ろにスマホを置く', 'ベースラインの後ろの、なるべく高いところに置きます。コートの四隅と、手前でサーブを待つ人が画面に入れば大丈夫です。三脚やフェンス用のホルダーがあると楽です。'),
            ('いつもどおり試合をする', '「撮影をはじめる」を押したら、あとはプレーするだけです。スコアは自動で数えて、ラリーごとにコールします。'),
            ('試合のあとに振り返る', '試合の画面で自分を1回タップすると、打球の図ができます。分析タブでは、週や月ごとのまとめも見られます。'),
        ],
    },
    'pricing': {
        'title': '料金',
        # The same rows in the same order on both cards, so each line compares like with like.
        'plans': [
            {'name': '無料プラン', 'price': '¥0', 'period': '', 'sub': 'ずっと無料',
             'items': [('打球の分析', '月60分'), ('AI コーチのアドバイス', '月2回'),
                       ('スコアの自動カウントと読み上げ', '無制限'), ('練習用ドリル', '無制限')]},
            {'name': 'プレミアムプラン', 'price': '¥1,980', 'period': '/月', 'sub': '年額 ¥15,800（月あたり約 ¥1,317）', 'badge': '7日間無料トライアル',
             'trial': '年額プランは7日間無料でお試しできます。\n期間中に解約すれば、料金はかかりません。',
             'items': [('打球の分析', '無制限'), ('AI コーチのアドバイス', '月100回'),
                       ('スコアの自動カウントと読み上げ', '無制限'), ('練習用ドリル', '無制限')]},
        ],
        'note': '価格は日本の App Store・Google Play での税込みの価格です。',
    },
    'privacy': {
        'title': 'プライバシー',
        'items': [
            ('ri-lock-line', '動画は外に出ない', '動画はあなたの端末にしか保存されません。サーバー側で処理するのは、動画から判定された骨格や打球の動きの情報のみです。'),
            ('ri-user-unfollow-line', 'ログインなしで使える', 'アカウント登録は不要です。インストールしてすぐに使えます。'),
            ('ri-eye-off-line', '広告も追跡もなし', '行動を追跡するツールは組み込んでおらず、広告用途などであなたの情報が外に漏れることもありません。'),
        ],
        'link': 'プライバシーポリシーを読む',
    },
    'faq': {
        'title': 'よくある質問',
        'items': [legal.SHARED_FAQ['ja'][k] for k in ('where', 'videos', 'accuracy', 'free', 'devices')],
        'more': 'サポートページを見る',
    },
    'cta': {'title': '撮るだけで|次の試合が変わる'},
    'footer': {
        'app': 'アプリ',
        'company': '開発元',
        'links': {'support': 'サポート', 'contact': 'お問い合わせ', 'privacy': 'プライバシーポリシー', 'terms': '利用規約', 'delete': 'アカウントの削除'},
        'companyLinks': {'home': 'Quests について', 'apps': 'Quests のアプリ'},
        'trademarks': 'Apple および Apple ロゴは、米国その他の国で登録された Apple Inc. の商標です。App Store は Apple Inc. のサービスマークです。Google Play および Google Play ロゴは Google LLC の商標です。',
    },
    'support': {
        'title': 'サポート | Pickle Up',
        'description': 'Pickle Up の使い方、よくある質問、お問い合わせ。',
        'h1': 'サポート',
        'lead': legal.SUPPORT_LEAD['ja'],
        'delete': ('アカウントとデータを削除したいときは、', 'アカウントとデータの削除', 'をご覧ください（アプリを削除したあとでも申し込めます）。'),
        'groups': legal.SUPPORT_GROUPS['ja'],
        'contact': {
            'title': 'お問い合わせ',
            'lead': '不具合のご報告、使い方のご質問、ご意見やご要望をお送りください。送信を押すと、内容を入れたメールの作成画面が開きます。',
            'required': '必須',
            'name': 'お名前',
            'namePlaceholder': '山田 太郎',
            'email': 'メールアドレス',
            'emailPlaceholder': 'you@example.com',
            'topic': 'お問い合わせの種類',
            'topicPlaceholder': '選んでください',
            'topics': {'bug': '不具合のご報告', 'howto': '使い方について', 'plan': 'プラン・購入について', 'account': 'アカウント・データについて', 'idea': 'ご意見・ご要望', 'other': 'その他'},
            'device': 'お使いの端末',
            'devicePlaceholder': '例：iPhone 15・iOS 18.1',
            'appVersion': 'アプリのバージョン',
            'appVersionPlaceholder': '例：1.0.0',
            'appVersionHint': 'アプリの「設定 › ヘルプ」の「バージョン」で確かめられます。アプリから開くと、自動で入ります。',
            'message': 'お問い合わせ内容',
            'messagePlaceholder': '起きたこと、そのときの操作、いつからか、などを書いてください。',
            'privacyNote': 'いただいた内容は、<a href="../privacy/">プライバシーポリシー</a>に従って扱います。',
            'submit': 'メールで送る',
            'errors': {'name': 'お名前を入力してください。', 'email': 'メールアドレスを入力してください。', 'emailFormat': 'メールアドレスの形式を確かめてください（例：name@example.com）。', 'topic': 'お問い合わせの種類を選んでください。', 'message': 'お問い合わせ内容を入力してください。'},
            'mailSubject': '[Pickle Up] お問い合わせ',
            'mailerTitle': 'メールの送り方を選ぶ',
            'mailerDescription': '使うメールを選んでください。入力した内容が入った作成画面が開きます。',
            'mailerDefault': 'いつものメールアプリ',
            'mailerOutlookWeb': 'Outlook（ウェブ版）',
            'close': '閉じる',
        },
    },
    'privacyPage': {
        'title': 'プライバシーポリシー | Pickle Up',
        'description': 'Pickle Up における情報の取り扱いについて。',
        'h1': 'プライバシーポリシー',
        'updated': '最終更新日',
        'lead': legal.PRIVACY_LEAD['ja'],
        'sections': legal.PRIVACY_SECTIONS['ja'],
    },
    'termsPage': {
        'title': '利用規約 | Pickle Up',
        'description': 'Pickle Up の利用規約。',
        'h1': '利用規約',
        'updated': '最終更新日',
        'lead': legal.TERMS_LEAD['ja'],
        'sections': legal.TERMS_SECTIONS['ja'],
    },
    'deletePage': {
        'title': 'アカウントの削除 | Pickle Up',
        'description': 'Pickle Up のアカウントとデータを削除する方法。アプリを削除したあとの申し込み方も。',
        'h1': 'アカウントとデータの削除',
        'updated': '最終更新日',
        'lead': legal.DELETE_LEAD['ja'],
        'sections': legal.DELETE_SECTIONS['ja'],
    },
}

EN = {
    'lang': 'en',
    'title': 'Pickle Up | Just film it, play better next game. Pickleball AI coach',
    'description': 'Prop your phone behind the court and play. Pickle Up keeps and calls the score, draws each of your shots on the court, shows where they go wrong (your drops land, your volleys find the net), and its AI coach tells you what to practise.',
    'nav': {'video': 'Video', 'features': 'Features', 'how': 'How it works', 'pricing': 'Pricing', 'privacy': 'Privacy', 'faq': 'FAQ', 'support': 'Support', 'download': 'Download', 'menu': 'Menu', 'menuOpen': 'Open menu', 'menuClose': 'Close menu'},
    'langSwitch': 'Change language',
    'soon': 'Coming soon',
    'free': 'Free to start',
    'qr': {'title': 'Get Pickle Up on your phone', 'hint': 'Scan with your camera to open the store', 'open': 'Show the QR code larger', 'close': 'Close'},
    'soonOne': {'appStore': 'iPhone version coming soon', 'googlePlay': 'Android version coming soon'},
    'storeAlt': {'appStore': 'Download on the App Store', 'googlePlay': 'Get it on Google Play'},
    'carousel': {'prev': 'Previous screen', 'next': 'Next screen', 'slide': 'Screen {n}'},
    'tabs': {
        '3d-me': 'All', 'drop-stats': 'Drops', 'out-stats': 'Outs', 'flat-opp-dink': 'Opponent',
        'flow': 'Score flow', 'outcomes': 'Endings', 'rallies': 'Each rally',
        'position': 'Position', 'partner': 'Partner',
        'coach': 'Coach', 'rewatch': 'Rewatch', 'drill': 'Drill', 'practice': 'Practice',
        'recording': 'Score', 'watch-score': 'Watch', 'recording-settings': 'Settings', 'voice-commands': 'Voice',
    },
    'hero': {
        'title': ['Just film it.', 'Play better next game.'],
        'lead': 'See the shots that lose you points, and your game changes. Your video shows your strengths and weak spots to practise.',
        'screen': '3d-all',
        'screenAlt': 'The sample match: the paths of 70 shots drawn on a 3D court, with outs and nets marked with orange ×s',
        'stats': [('In rate (drops)', '86%'), ('Height over the net (median)', 'about 15 cm'), ('Misses', ('Net', 5), ('Out', 3))],
    },
    'video': {
        'title': 'See it in action',
        'youtube': 'kiaW3RBNYPo',
        'name': 'Pickle Up overview',
        'description': 'Pickle Up analyses your pickleball match from a single video: shot analysis, AI coach and position, rallies and score calls.',
        'length': '1:18', 'duration': 'PT1M18S', 'uploaded': '2026-12-23',
        'play': 'Play video', 'close': 'Close',
    },
    'features': {
        'title': 'Features',
        'count': '{n} / {total}',
        'items': [
            {
                'id': 'shots', 'nav': 'Shots',
                'title': 'Every shot you hit, analysed on the court',
                'body': 'See the path and landing spot of every shot. Filter by shot to find the ones you win with, and the ones that cost you points. Switch to your partner’s or opponents’ shots too.',
                'slides': [
                    ('3d-me', 'You selected, in 3D: the paths of your 70 shots, filtered by shot type, bounce and result'),
                    ('drop-stats', 'Drops only, seen from the side in 3D, with their analysis: all 7 peaked on your side, 86% in, 100% reached the kitchen, about 20 cm over the net'),
                    ('out-stats', 'Only the 10 outs, with their analysis: height at the net, shot speed and volley share'),
                    ('flat-opp-dink', "Opponent 2's 38 dinks only, drawn on the court from above: most land in your kitchen, with misses marked with orange ×s"),
                ],
            },
            {
                'id': 'rallies', 'nav': 'Rallies',
                'title': 'Look back on|every rally',
                'body': 'For each rally, see who served, how it ended and which of your shots went in or out. See at a glance which shots won and lost points.',
                'slides': [
                    ('flow', 'The score flow after the match: won 11–8, 42 rallies in 19 minutes'),
                    ('outcomes', 'How rallies ended: the 23 rallies won and 19 lost, split into errors and winners'),
                    ('rallies', 'Rally by rally: the 6–5 side-out rally opened, showing the serve, how it ended, your shots in and out, the last shot, position, when you reached the kitchen and the gap to your partner'),
                ],
            },
            {
                'id': 'position', 'nav': 'Position',
                'title': 'See where|you stood',
                'body': 'See whether you got to the kitchen line and how you and your partner lined up, on court diagrams with numbers.',
                'slides': [
                    ('position', 'Court position: where you stood during rallies, shaded by time, 54% at the kitchen line'),
                    ('partner', 'Partner teamwork: how the two of you lined up on a court diagram, with a median side-to-side gap of 2.91 m'),
                ],
            },
            {
                'id': 'coach', 'nav': 'Coach',
                'title': 'Turn weak spots|into strengths||Your AI coach|picks the drills',
                'body': 'From your match numbers, the AI coach points out what went well and what to fix, and finds drills for your level.',
                'slides': [
                    ('coach', 'An example of AI coach advice: a match summary, three things that went well, and what to improve'),
                    ('rewatch', 'Three rallies to rewatch, and three suggested drills'),
                    ('drill', "The Three-target dinking drill: a court diagram of dinks to the left, middle and right of your partner's kitchen, level 3.0–4.0"),
                    ('practice', 'The Practice tab, with drills suggested for your level and drills by shot'),
                ],
            },
            {
                'id': 'score', 'nav': 'Score',
                'title': 'It keeps score and calls it out',
                'body': 'After every rally, the app calls the score out loud. No miscounts. Just play. On Apple Watch, see the score and who is serving at a glance.',
                'note': 'Score off? Fix it by voice or on Apple Watch.',
                'audio': {'src': 'score-call-en.mp3', 'label': 'Hear a score call'},
                'slides': [
                    ('recording', 'Recording a match: the whole court and all four players in view, the score 10–7 shown, with the score call switched on'),
                    ('watch-score', 'The score on Apple Watch: opponents 7, you 10, with the serve marker on your side'),
                    ('recording-settings', 'Match settings opened while recording: score call, voice fixes, format, points to win, win by 2 and scoring, changed without stopping'),
                    ('voice-commands', 'Voice commands while recording: say "Correction, 4-2" to fix the score, or "Undo" to take back the last point'),
                ],
            },
        ],
    },
    'how': {
        'title': 'How it works',
        'steps': [
            ('Put your phone behind the court', 'Behind the baseline, as high as you can. You need all four corners in view, plus the server waiting on your side. A tripod or a fence mount makes it easy.'),
            ('Play as usual', 'Tap Start recording and play. The score is kept and called after every rally.'),
            ('Look back after the match', 'Tap yourself once on the match screen to get your shot map. The Insights tab adds up your weeks and months.'),
        ],
    },
    'pricing': {
        'title': 'Pricing',
        'plans': [
            {'name': 'Free plan', 'price': '$0', 'period': '', 'sub': 'Free forever',
             'items': [('Shot analysis', '60 min a month'), ('AI coach advice', '2 a month'),
                       ('Score kept and called out', 'Unlimited'), ('Practice drills', 'Unlimited')]},
            {'name': 'Premium plan', 'price': '$19.99', 'period': '/month', 'sub': 'Or $159.99 a year (about $13.33 a month)', 'badge': '7-day free trial',
             'trial': 'Try the yearly plan free for 7 days.\nCancel before it ends and you pay nothing.',
             'items': [('Shot analysis', 'Unlimited'), ('AI coach advice', '100 a month'),
                       ('Score kept and called out', 'Unlimited'), ('Practice drills', 'Unlimited')]},
        ],
        'note': 'Prices are in US dollars and vary by country; your app store shows yours.',
    },
    'privacy': {
        'title': 'Privacy',
        'items': [
            ('ri-lock-line', 'Videos never leave it', 'Videos are saved only on your phone. Our servers only handle the body and ball movement worked out from the video.'),
            ('ri-user-unfollow-line', 'No sign-up', 'No account needed. Install it and start right away.'),
            ('ri-eye-off-line', 'No ads, no tracking', 'There are no tracking tools in the app, and your information never leaves it for advertising or anything like it.'),
        ],
        'link': 'Read the privacy policy',
    },
    'faq': {
        'title': 'Questions',
        'items': [legal.SHARED_FAQ['en'][k] for k in ('where', 'videos', 'accuracy', 'free', 'devices')],
        'more': 'Visit the support page',
    },
    'cta': {'title': 'Just film it. Play better next game.'},
    'footer': {
        'app': 'App',
        'company': 'Made by',
        'links': {'support': 'Support', 'contact': 'Contact', 'privacy': 'Privacy policy', 'terms': 'Terms of use', 'delete': 'Delete your account'},
        'companyLinks': {'home': 'About Quests', 'apps': 'Apps by Quests'},
        'trademarks': 'Apple and the Apple logo are trademarks of Apple Inc., registered in the U.S. and other countries. App Store is a service mark of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.',
    },
    'support': {
        'title': 'Support | Pickle Up',
        'description': 'How to use Pickle Up, answers to common questions, and how to reach us.',
        'h1': 'Support',
        'lead': legal.SUPPORT_LEAD['en'],
        'delete': ('To delete your account and data, see ', 'Delete your account and data', ' (you can ask even after removing the app).'),
        'groups': legal.SUPPORT_GROUPS['en'],
        'contact': {
            'title': 'Contact us',
            'lead': 'Report a problem, ask how something works, or send us your ideas. Sending opens your email app with your message filled in.',
            'required': 'Required',
            'name': 'Name',
            'namePlaceholder': 'Alex Smith',
            'email': 'Email',
            'emailPlaceholder': 'you@example.com',
            'topic': 'What is it about?',
            'topicPlaceholder': 'Choose one',
            'topics': {'bug': 'Something isn’t working', 'howto': 'How to use the app', 'plan': 'Plans and purchases', 'account': 'Account and data', 'idea': 'Ideas and requests', 'other': 'Something else'},
            'device': 'Your phone',
            'devicePlaceholder': 'e.g. iPhone 15, iOS 18.1',
            'appVersion': 'App version',
            'appVersionPlaceholder': 'e.g. 1.0.0',
            'appVersionHint': 'Find it under Version in the app’s Settings › Help. Opened from the app, it is filled in for you.',
            'message': 'Message',
            'messagePlaceholder': 'What happened, what you were doing, and since when.',
            'privacyNote': 'We handle your message under our <a href="../privacy/">privacy policy</a>.',
            'submit': 'Continue to email',
            'errors': {'name': 'Please enter your name.', 'email': 'Please enter your email address.', 'emailFormat': 'Please check the email address (e.g. name@example.com).', 'topic': 'Please choose what it is about.', 'message': 'Please write your message.'},
            'mailSubject': '[Pickle Up] Contact',
            'mailerTitle': 'Choose your email app',
            'mailerDescription': 'Select your email service. A compose window opens with your message filled in.',
            'mailerDefault': 'Default mail app',
            'mailerOutlookWeb': 'Outlook (web)',
            'close': 'Close',
        },
    },
    'privacyPage': {
        'title': 'Privacy policy | Pickle Up',
        'description': 'How Pickle Up handles your information.',
        'h1': 'Privacy policy',
        'updated': 'Last updated',
        'lead': legal.PRIVACY_LEAD['en'],
        'sections': legal.PRIVACY_SECTIONS['en'],
    },
    'termsPage': {
        'title': 'Terms of use | Pickle Up',
        'description': 'The terms of use of Pickle Up.',
        'h1': 'Terms of use',
        'updated': 'Last updated',
        'lead': legal.TERMS_LEAD['en'],
        'sections': legal.TERMS_SECTIONS['en'],
    },
    'deletePage': {
        'title': 'Delete your account | Pickle Up',
        'description': 'How to delete your Pickle Up account and data, also after removing the app.',
        'h1': 'Delete your account and data',
        'updated': 'Last updated',
        'lead': legal.DELETE_LEAD['en'],
        'sections': legal.DELETE_SECTIONS['en'],
    },
}

# The card on the /apps/ list.
APP_CARD = {
    'ja': {'title': 'Pickle Up', 'body': 'ピックルボールの試合を撮るだけで、スコアを自動で数え、あなたの打球をコートの図で振り返り、AI コーチが次に直すポイントを教えるアプリ。', 'cta': '詳しく見る'},
    'en': {'title': 'Pickle Up', 'body': 'Film your pickleball games: the score is kept and called for you, every shot you hit is drawn on the court, and an AI coach tells you what to work on next.', 'cta': 'Learn more'},
}
