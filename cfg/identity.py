# identity.py ---------------------------------------------------------------------------------------------

# --- config ---
TRACKS = {
      'a': 'First principles, from scratch'
    , 'b': 'Enterprise-grade, off the shelf'
}
IX = dict(
    bg='#EAF0F7', fg='#14233B', muted='#4A5B75', head_bg='#D5DEEA', head_fg='#14233B', line='#C3CEDC', link='#1D4ED8'
)

# overall .................................................................................................

FONT = "system-ui,-apple-system,'Segoe UI',sans-serif"

THEMES = { # Track A, Track B, Neutral
    'a': dict(
        head_bg='#EEF2F7', head_fg='#475569', muted_fg='#94A3B8', rule='#64748B',
        body_bg='#F8FAFC', body_fg='#1E293B', zebra='#F1F5F9', hover='#E2E8F0',
        ban_fg ='#1E293B', ban_sub='#475569', ban_line='#CBD5E1',
        bar   ='linear-gradient(180deg,#64748B,#334155)',
        ban_bg='linear-gradient(135deg,#F8FAFC 0%,#EEF2F7 100%)',
        line  ='#E2E8F0',     outer='#CBD5E1', shadow='0 1px 3px rgba(15,23,42,.10)',
        warn  ='#A16207',   warn_bg='rgba(161, 98,  7,.10)', ok='#0F766E', ok_bg='rgba(15,118,110,.10)',
        accent='#8E4F9F', accent_bg='rgba(142, 79,159,.06)',
        llm   ='#5B6CC9',    llm_bg='rgba( 91,108,201,.10)',
    ),
    'b': dict(
        head_bg='#07142A', head_fg='#C8A24A', muted_fg='#9FB0C8', rule='#C8A24A',
        body_bg='#0B1B33', body_fg='#F4EFE3', zebra='#0E2240', hover='#142C50',
        ban_fg ='#F4EFE3', ban_sub='#B9C2D3', ban_line='#1E3354',
        bar    ='linear-gradient(180deg,#E4C77B 0%,#C8A24A 50%,#8F6F2A 100%)',
        ban_bg='linear-gradient(135deg,#0B1B33 0%,#07142A 100%)',
        line  ='#1E3354',     outer='#1E3354', shadow='0 4px 10px rgba(3,10,25,.35)',
        warn  ='#F2A38C',   warn_bg='rgba(242,163,140,.14)', ok='#7FD1C0', ok_bg='rgba(127,209,192,.14)',
        accent='#C8A24A', accent_bg='rgba(200,162, 74,.12)',
        llm   ='#8FA2F5',    llm_bg='rgba(143,162,245,.10)',
    ),
    'n': dict(
        head_bg='#D5DEEA', head_fg='#14233B', muted_fg='#94A3B8', rule='#4A5B75',
        body_bg='#EAF0F7', body_fg='#14233B', zebra='#E1E8F2', hover='#D5DEEA',
        ban_fg ='#14233B', ban_sub='#4A5B75', ban_line='#C3CEDC',
        bar    ='linear-gradient(180deg,#6B7C95,#14233B)',
        ban_bg ='linear-gradient(135deg,#EAF0F7 0%,#DDE5F0 100%)',
        line  ='#C3CEDC',   outer='#C3CEDC', shadow='0 1px 3px rgba(15,23,42,.10)',
        warn  ='#A16207',   warn_bg='rgba(161, 98,  7,.10)', ok='#0F766E', ok_bg='rgba(15,118,110,.10)',
        accent='#8E4F9F', accent_bg='rgba(142, 79,159,.06)',
        llm   ='#5B6CC9',    llm_bg='rgba( 91,108,201,.10)',
    ),
}

TRACK_CSS = '<style>' + ''.join(
    f".t-{k}{{"
    f"--bg:{t['body_bg']};--fg:{t['body_fg']};--hbg:{t['head_bg']};--hfg:{t['head_fg']};--mfg:{t['muted_fg']};"
    f"--cd:{t['zebra']};--ln:{t['line']};--rl:{t['rule']};--bar:{t['bar']};--ban:{t['ban_bg']};"
    f"--bt:{t['ban_fg']};--bs:{t['ban_sub']};--bl:{t['ban_line']};--bsh:{t['shadow']};"
    f"--warn:{t['warn']};--warnbg:{t['warn_bg']};"
    f"--acc:{t['accent']};--accbg:{t['accent_bg']};"
    f"--llm:{t['llm']};--llmbg:{t['llm_bg']};"
    f"}}"
    for k, t in THEMES.items()
) + """
:is(.t-a,.t-b,.t-n) :is(h1,h2,h3,h4,h5,h6){color:var(--hfg)!important}
:is(.t-a,.t-b,.t-n) :is(code,pre){background:var(--cd)!important;color:var(--fg)!important;border:1px solid var(--ln);border-radius:4px}
:is(.t-a,.t-b,.t-n) li{margin:.15em 0}
:is(.t-a,.t-b,.t-n) li>p{margin:0}
:is(.t-a,.t-b,.t-n) code{padding:.1em .35em;font-size:.92em}
:is(.t-a,.t-b,.t-n) pre{padding:10px 12px;overflow:auto}
:is(.t-a,.t-b,.t-n) pre code{background:none!important;border:0;padding:0}
:is(.t-a,.t-b,.t-n) pre code *{color:inherit!important}
:is(.t-a,.t-b,.t-n).card>:first-child{margin-top:0!important}
:is(.t-a,.t-b,.t-n).card>:last-child{margin-bottom:0!important}
:is(.t-a,.t-b,.t-n).card{background:var(--bg);color:var(--fg);border:1px solid var(--ln);border-radius:8px;
                    box-shadow:inset 4px 0 0 var(--rl);padding:16px 20px;margin:12px 0}
.bn{position:relative;display:block;flex-direction:column;margin:0 0 12px;padding:16px 22px 16px 30px;
    border:1px solid var(--bl);border-radius:10px;overflow:hidden;background:var(--ban);box-shadow:var(--bsh);
    font-family:system-ui,-apple-system,'Segoe UI',sans-serif}
.bn>:first-child{margin-top:0!important}
.bn>:last-child{margin-bottom:0!important}
.bn-eb + *{margin-top:0!important}
.bn::before{content:'';position:absolute;inset:0 auto 0 0;width:8px;background:var(--bar)}
.bn-eb{margin-bottom:8px;color:var(--rl);font:600 11px/1 system-ui,-apple-system,'Segoe UI',sans-serif;
       letter-spacing:.16em;text-transform:uppercase}
.bn :is(h1,h2,h3){margin:0;padding:0;border:0;color:var(--bt)!important;font-family:inherit;font-weight:300;letter-spacing:-.01em}
.bn :is(h3,h4){margin:.3em 0 .3em!important}
.bn :is(h1,h2,h3,h4) :is(a.anchor-link,a.headerlink,a[href^="#"]){display:none!important}
.bn :is(.t-a,.t-b,.t-n) :is(p:not(.bn-sub),li){color:var(--fg)!important}
.bn{color:var(--bt)}
.bn p.bn-sub{margin:6px 0 0;color:var(--bs);font:300 14px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif}
.bn-trk{position:absolute;top:14px;right:18px;display:flex;gap:4px;
        font:600 11px/1 system-ui,sans-serif;letter-spacing:.08em}
.bn-trk i{font-style:normal;padding:6px 12px;border-radius:999px;border:1px solid var(--ln);color:var(--rl)}
.bn-trk i.on{background:var(--rl);border-color:var(--rl);color:var(--bg)}
.bn h3.tt{color:var(--acc)!important}
.prompt{margin:.8em 0 1em;padding:.7em 1em;border-left:3px solid var(--acc);
        border-radius:6px;background:var(--accbg);font-size:.95em}
.prompt-title {color: var(--acc);font-weight:900;}
.t-a .legend,.t-b .legend,.t-n .legend{margin:6px 0 0;color:var(--fg);opacity:.7;font:italic 12px/1.4 system-ui,-apple-system,'Segoe UI',sans-serif}
.t-a .legend a,.t-n .legend a{color:#1D4ED8!important;text-decoration:underline;text-underline-offset:2px}
.t-b .legend a{color:var(--hfg)!important;text-decoration:underline;text-underline-offset:2px}
.dist-row{display:flex;gap:12px;justify-content:center;margin:0 0 12px;align-items:flex-end}
.dist-row>div{flex:0 0 calc((100% - 12px*(var(--n) - 1)) / var(--n));min-width:0;text-align:center}
.dist-row img{max-width:100%;height:auto;background:transparent!important}
.qa{display:flex;gap:.6em;align-items:baseline;margin:.35em 0}
.qa b{flex:none;white-space:nowrap}
.qa span{flex:1;min-width:0}
.qa b{flex:none;padding:.1em .7em;border:1px solid var(--rl);border-radius:999px;
      color:var(--hfg);font-size:11px;letter-spacing:.08em;text-transform:uppercase}
.qa img{height:1.1em;width:auto;vertical-align:-.15em;margin:0 .3em}
.qa-icon { font-size: 26px; }
.hd{font:300 24px/1.2 system-ui,-apple-system,'Segoe UI',sans-serif;color:var(--fg);margin:.2em 0 .7em}
.hd small{font-size:12px;font-weight:600;letter-spacing:.04em;color:var(--hfg);border:1px solid var(--ln);
          border-radius:999px;padding:.1em .7em;margin-left:.6em;vertical-align:middle}
.sh{font-weight:600;font-size:15px;color:var(--hfg);margin:1.3em 0 .4em}
.note{font-size:13px;opacity:.8;margin:.2em 0 .8em}
.kpis{display:flex;gap:10px;flex-wrap:wrap;margin:.8em 0}
.kpi{flex:1 1 9rem;padding:.7em .9em;border:1px solid var(--ln);border-radius:8px;background:var(--cd)}
.kpi small{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--hfg)}
.kpi b{display:block;font-size:22px;font-weight:600;color:var(--fg)}
.kpi span{font-size:12px;opacity:.75}
.pill{font-size:.5em;font-weight:600;letter-spacing:.04em;color:var(--hfg);border:1px solid var(--ln);
      border-radius:999px;padding:.1em .7em;margin-left:.6em;vertical-align:middle;white-space:nowrap}
.warn{color:var(--warn)!important}
.llm{margin:1em 0;padding:.8em 1em;border:1px solid var(--llm);border-radius:8px;background:var(--llmbg)}
.llm .by{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--llm);margin-bottom:.4em}
.unit-tests-log{margin:.5em 0 0;padding:.8em 1em;max-height:420px;overflow:auto;border-radius:6px;
           background:#0D1117!important;color:#C9D1D9!important;border:1px solid #30363D;color-scheme:dark;
           white-space:pre-wrap;overflow-wrap:anywhere;
           font:12.5px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.unit-tests-ok{color:#3fb950;font-weight:600;}
.unit-tests-fail{color:#f85149;font-weight: 600;}
</style>"""
