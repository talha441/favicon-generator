#!/usr/bin/env python3
import argparse,html,sys
def make_svg(text,bg1="#0EA5E9",bg2="#7C4DFF",fg="#FFFFFF"):
    label=html.escape(text[:3].upper())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs><rect width="128" height="128" rx="28" fill="url(#g)"/><text x="64" y="82" text-anchor="middle" font-family="Arial Black,Arial" font-size="52" fill="{fg}">{label}</text></svg>'''
def main():
    a=argparse.ArgumentParser();a.add_argument("text");a.add_argument("--bg1",default="#0EA5E9");a.add_argument("--bg2",default="#7C4DFF");a.add_argument("--out",default="favicon.svg");x=a.parse_args()
    open(x.out,"w").write(make_svg(x.text,x.bg1,x.bg2));print(f"Saved {x.out} — add: <link rel=\"icon\" href=\"{x.out}\">");return 0
if __name__=="__main__":sys.exit(main())
