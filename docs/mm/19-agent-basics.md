# 19. AI Agent အခြေခံ

Agent ဆိုတာ tool ရွေး၊ ခေါ်၊ result စစ်တဲ့ program ပါ။ Zepa SDK က contract ပေးတယ် — tool name, input schema, deny-by-default permission, audit log။

## အဆင့် ၁
- **Tool**: name, description, schema, permission, handler
- **Grant**: ခွင့်ပြုချက် ဥပမာ `fs.read:./data`, `pure:`
- **Registry**: tool တွေ ထိန်းပြီး call တိုင်း စစ်တယ်
- **Audit**: allowed / denied / not_checked မှတ်တယ်

## အဆင့် ၂ Install
```bash
npm install @zepalang/sdk@0.3.0
pip install zepa-sdk==0.3.0
cargo add zepa-sdk@0.3.0
go get github.com/ZepaLang-Dev/zepa-sdk-go@v0.3.0
```

## သတိ
Published SDK က v0.3.0 ပါ (npm, PyPI, crates.io, Go proxy မှာ 2026-12-31 ကတည်းက live)၊ ဒါကြောင့် install command တွေမှာ 0.3.0 pin ထားပါတယ်။ Registry က OS sandbox မဟုတ်ပါ။ Grant ကျဉ်းကျဉ်းပဲ ပေးပါ။

## လေ့ကျင့်ရန်
Pure tool တစ်ခု ထပ်ထည့်ပြီး audit ဖတ်ပါ။
