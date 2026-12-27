// サイト表示設定。値を変更して main に push すると反映されます。
// このファイルは公開されるため、秘密情報は書かないでください。
window.SITE_CONFIG = {
  // Offices に Quests Ltd.（Marshall）を表示するか
  showMarshallOffice: false,
  // LP に表示する法人名（"Quests" または "Quests Bay"）。Offices の正式名称は変わりません
  companyName: "Quests",
  // Solutions に載せるデモ動画（書き方は README の「表示設定」）。表示する動画が 0 本の段は隠れ、
  // 法人向け・個人向けとも 0 本ならセクションとメニューの項目も隠れます。
  // show: false の動画も ID は誰でも見られるため、未公開の動画はここに書かないでください。
  solutions: [
    {
      id: "ai-visual-inspection",
      category: "business",
      show: true,
      video: { en: "aAw5N0cP-RI", ja: "sdY2_F9St-M" },
      title: { en: "AI Visual Inspection", ja: "AI外観検査" },
      description: {
        en: "AI finds defects in circuit board images, estimates the likely root cause and drafts the quality report.",
        ja: "基板の画像からAIが不良を見つけ、原因工程の推定から品質報告書の下書きまで行います。",
      },
    },
    {
      id: "ai-claim-assessment",
      category: "business",
      show: true,
      video: { en: "YbYUzxvGqRQ", ja: "8v0HewJtLes" },
      title: { en: "AI Auto Claims Assessment", ja: "AI自動車保険査定" },
      description: {
        en: "AI pinpoints the damage in photos of the car, checks it against the accident report and calculates an itemized payout.",
        ja: "事故車の写真からAIが損傷を特定し、事故報告書と照らし合わせて、支払額を項目ごとに算出します。",
      },
    },
    {
      id: "ai-aml-investigation",
      category: "business",
      show: true,
      video: { en: "PB7vu6Ai_18", ja: "dAuABiRaa_0" },
      title: { en: "AI AML Investigation", ja: "AIマネロン調査" },
      description: {
        en: "AI triages transaction alerts, traces the flow of funds and drafts the suspicious transaction report.",
        ja: "取引アラートをAIが一次調査し、資金の流れの分析から疑わしい取引の届出書の下書きまで行います。",
      },
    },
    // アプリは動画の代わりに link（紹介ページ）と image（16:9 の画像）を書く。書き方は README の「アプリのカード」
    {
      id: "pickle-up",
      category: "consumer",
      show: true,
      link: { en: "/en/apps/pickle-up/", ja: "/ja/apps/pickle-up/" },
      image: { en: "/images/apps/pickle-up/card-en.webp", ja: "/images/apps/pickle-up/card-ja.webp" },
      title: "Pickle Up",
      description: {
        en: "Film your pickleball games and play better next time. Find your strong and weak shots and what to practise.",
        ja: "撮るだけで次の試合が変わる。ピックルボールの試合動画から得意と苦手なショットを見つけ、次の練習につなげます。",
      },
      // リリース後に各ストアの URL を入れると、バッジからストアへ飛べる（scripts/app_pages/pickle_up.py の STORES も同じ URL に）
      stores: { appStore: "https://apps.apple.com/app/id6840292086", googlePlay: "https://play.google.com/store/apps/details?id=com.it.quests.pickleup" },
    },
    // ▼ ローカル確認用のテスト動画（使うときはコメントを外す。本番に出さないこと）
    // { id: "test-business-1", category: "business", show: true,
    //   video: { en: "aqz-KE-bpKQ", ja: "jNQXAC9IVRw" },
    //   title: { en: "AI Document Assistant (test)", ja: "AI文書アシスタント（テスト）" },
    //   description: { en: "Reads contracts and reports, then answers questions in seconds.", ja: "契約書やレポートを読み込み、質問に数秒で回答します。" } },
    // { id: "test-business-2", category: "business", show: true,
    //   video: { en: "M7lc1UVf-VE" },
    //   title: { en: "Demand Forecasting Dashboard (test)", ja: "需要予測ダッシュボード（テスト）" },
    //   description: { en: "English video only: the Japanese page shows the same video." } },
    // { id: "test-consumer-1", category: "consumer", show: true,
    //   video: { ja: "jNQXAC9IVRw" },
    //   title: { ja: "日本語のみの動画（テスト）" },
    //   description: { ja: "日本語だけ設定した例です。英語ページでもこの動画と文が表示されます。" } },
    // { id: "test-consumer-2", category: "consumer", show: true,
    //   video: "aqz-KE-bpKQ", title: "Same Title in Both Languages (test)" },
    // { id: "test-consumer-3", category: "consumer", show: true,
    //   video: { en: "M7lc1UVf-VE", ja: "M7lc1UVf-VE" },
    //   title: { en: "Third Video: arrows appear (test)", ja: "3本目：矢印が表示されます（テスト）" },
    //   description: { en: "Line one\nLine two", ja: "1行目\n2行目" } },
    // { id: "test-business-3", category: "business", show: true, video: "aqz-KE-bpKQ",
    //   title: { en: "Business demo 3 (test)", ja: "法人向けデモ 3（テスト）" } },
    // { id: "test-business-4", category: "business", show: true, video: "jNQXAC9IVRw",
    //   title: { en: "Business demo 4 (test)", ja: "法人向けデモ 4（テスト）" } },
    // { id: "test-business-5", category: "business", show: true, video: "M7lc1UVf-VE",
    //   title: { en: "Business demo 5 (test)", ja: "法人向けデモ 5（テスト）" } },
    // { id: "test-business-6", category: "business", show: true, video: "aqz-KE-bpKQ",
    //   title: { en: "Business demo 6 (test)", ja: "法人向けデモ 6（テスト）" } },
    // { id: "test-consumer-4", category: "consumer", show: true, video: "jNQXAC9IVRw",
    //   title: { en: "Consumer demo 4 (test)", ja: "個人向けデモ 4（テスト）" } },
    // { id: "test-consumer-5", category: "consumer", show: true, video: "M7lc1UVf-VE",
    //   title: { en: "Consumer demo 5 (test)", ja: "個人向けデモ 5（テスト）" } },
    // ▲ ここまでテスト
    // {
    //   id: "ai-chatbot",                // リンク名（#solutions-ai-chatbot）。英小文字・数字・ハイフン
    //   category: "business",            // "business"（法人向け）または "consumer"（個人向け）
    //   show: true,
    //   video: { en: "YouTubeのID", ja: "YouTubeのID" },  // 片方だけでも可（もう片方の言語でも表示）
    //   title: { en: "AI Chatbot", ja: "AIチャットボット" },
    //   description: { en: "...", ja: "..." },
    //   preview: "/videos/solutions/ai-chatbot.mp4",     // 任意: カードで流す数秒の無音ループ映像
    // },
  ],
};
