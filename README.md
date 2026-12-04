# Microgenn social media posters

Assets for the n8n social posting and reel automation (Hostinger KVM 4 staging server).

- `posters/` - 10 product posters, 1080x1350 PNG (Facebook / Instagram feed)
- `reels/scenes/` - 3 vertical 1080x1920 scenes per product (hook, solve, cta) for reels
- `reels/sample/` - sample silent reel
- `src/render_posters.py` - regenerates posters and reel scenes (Playwright + Chrome)
- `microgenn-daily-post-workflow.json` - n8n daily post workflow (needs Meta tokens)
- `microgenn-reel-workflow.json` - n8n reel workflow
- `Microgenn_12_Post_Captions.md` - 12 post captions

Note: Instagram and Facebook can only fetch images from a public URL.
