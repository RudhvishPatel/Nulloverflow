"""Line-art scene illustrations (original drawings) in the studio style:
flat elevations on a ground line, 2.5px ink strokes, lime accent fills, small sign labels.
viewBox 0 0 240 140, ground at y=128. Class "l" = lime fill, "k" = ink fill, "w" = cream fill."""

def svg(body, label):
    return (f'<svg class="scene" viewBox="0 0 240 140" role="img" aria-label="{label}">'
            f'{body}<path d="M8 128h224"/></svg>')

def tag(x, y, w, text, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect class="l" x="0" y="0" width="{w}" height="16" style="stroke:none"/>'
            f'<text x="{w/2}" y="11.5" text-anchor="middle">{text}</text></g>')

S = {}

# 01 Local businesses — corner shop, striped awning, blade sign, bench + planter
S["shop"] = svg(
    '<path d="M40 128V56h108v72"/><path d="M34 56h120"/>'
    '<path class="l" d="M36 56l8-18h100l8 18z"/><path d="M58 38l-4 18M76 38l-2 18M94 38v18M112 38l2 18M130 38l4 18"/>'
    '<path d="M44 38V30h100v8"/><rect x="54" y="74" width="44" height="30"/><path d="M76 74v30"/>'
    '<rect x="110" y="72" width="26" height="56"/><circle cx="130" cy="102" r="1.8" class="k"/>'
    '<path d="M148 64h22M166 64v8"/>' + tag(154, 72, 28, "OPEN") +
    '<path d="M176 128v-12h34v12M172 116h42"/><path class="l" d="M196 104h14l-2 12h-10z"/><path d="M203 104c-6-10 2-16 0-24M203 92c5-4 10-4 12-2"/>', "Corner shop")

# 02 Restaurants & retail — café with cup sign + boutique with hanger sign
S["food"] = svg(
    '<path d="M24 128V60h92v68M116 128V48h100v80"/><path d="M20 60h100M112 48h108"/>'
    '<rect class="l" x="36" y="40" width="68" height="16"/><path d="M54 44h10v6a5 5 0 0 1-10 0zM64 46h3a2 2 0 0 1 0 4h-3M74 44h24M74 50h18"/>'
    '<rect x="34" y="76" width="44" height="34"/><path d="M40 104h32M46 104v-10h20v10"/><rect x="88" y="76" width="20" height="52"/>'
    '<rect x="128" y="70" width="56" height="42"/><path d="M156 82l-14 10h28zM156 82v-4a3 3 0 1 1 3-3"/>'
    '<rect x="192" y="70" width="18" height="58"/><path class="k" d="M128 112h56v4h-56z"/>' + tag(132, 30, 48, "SHOP"), "Café and boutique")

# 03 Professional firms — townhouse office, columns, plaque, steps
S["firm"] = svg(
    '<path d="M50 128V40h140v88"/><path d="M42 40h156l-8-12H50z"/>'
    '<rect x="64" y="52" width="22" height="26"/><rect x="109" y="52" width="22" height="26"/><rect x="154" y="52" width="22" height="26"/>'
    '<path d="M64 65h22M109 65h22M154 65h22"/>'
    '<path d="M98 128V90h44v38"/><path d="M92 90h56"/><path d="M104 94v34M136 94v34"/>'
    '<rect x="112" y="98" width="16" height="30"/><rect class="l" x="68" y="96" width="20" height="12"/><path d="M72 102h12"/>'
    '<path d="M88 128h64v-6H88z"/><rect class="l" x="154" y="96" width="20" height="12"/><path d="M158 102h12"/>', "Office townhouse")

# 04 Contractors & builders — framed house under construction, ladder, sawhorse with hard hat
S["build"] = svg(
    '<path d="M30 128V70l50-34 50 34v58"/><path d="M30 70h100"/>'
    '<path d="M46 128V70M62 128V70M78 128V70M98 128V70M114 128V70M30 98h100"/>'
    '<path d="M80 36v34M56 52l24-16 24 16"/>'
    '<path d="M150 128l14-80M172 128l14-80M154 108h20M158 88h20M162 68h20"/>'
    '<path d="M196 128l8-22h22l8 22M204 106h22"/>'
    '<path class="l" d="M202 106a13 13 0 0 1 26 0z"/><path d="M198 106h34"/>' + tag(36, 112, 42, "PERMIT", -0), "House framing")

# 05 Real estate — two homes, swing-post sale sign
S["estate"] = svg(
    '<path d="M24 128V78l34-28 34 28v50"/><path d="M18 82l40-34 40 34"/><rect x="48" y="98" width="20" height="30"/><rect class="l" x="34" y="86" width="12" height="12"/>'
    '<path d="M98 128V90l26-20 26 20v38"/><rect x="112" y="102" width="12" height="12"/><rect x="128" y="102" width="12" height="26"/>'
    '<path d="M176 128V60M176 64h46M196 64v6M216 64v6"/>' + tag(188, 72, 36, "SALE") +
    '<path d="M188 72h36v16h-36z"/>', "Homes with sale sign")

# 06 New locations — storefront behind a ribbon, coming-soon banner, pin
S["pin"] = svg(
    '<path d="M44 128V58h152v70"/><path d="M38 58h164"/>'
    '<rect x="58" y="72" width="54" height="40"/><rect x="128" y="72" width="54" height="56"/>'
    + tag(70, 86, 30, "SOON") +
    '<path class="l" d="M20 104h200v8H20z"/><path d="M114 100l6 8-6 8M126 100l-6 8 6 8"/>'
    '<path class="l" d="M120 14a12 12 0 0 0-12 12c0 10 12 22 12 22s12-12 12-22a12 12 0 0 0-12-12z"/><circle class="w" cx="120" cy="26" r="4"/>', "New storefront opening")

# 07 Home services & trades — house, AC condenser, service van
S["trade"] = svg(
    '<path d="M20 128V74l40-30 40 30v54"/><path d="M14 78l46-36 46 36"/><rect x="34" y="88" width="18" height="16"/><rect x="62" y="96" width="18" height="32"/>'
    '<rect x="104" y="104" width="26" height="24"/><circle cx="117" cy="116" r="8"/><path d="M117 108v16M109 116h16"/>'
    '<path d="M146 128v-38h56l20 18v20"/><path class="l" d="M146 92h56v18h-56z"/><path d="M202 90v20h20"/>'
    '<circle class="w" cx="164" cy="128" r="9"/><circle class="w" cx="208" cy="128" r="9"/><path d="M156 101h38" style="stroke:#181A17"/>', "House with AC unit and service van")

# 08 E-commerce & D2C — laptop store page + stacked parcels
S["cart"] = svg(
    '<rect x="24" y="48" width="104" height="66" rx="3"/><path d="M14 114h124l-6 8H20z"/>'
    '<rect class="l" x="34" y="60" width="36" height="42"/><path d="M80 64h38M80 74h28M80 92h22"/><rect class="k" x="80" y="82" width="22" height="6"/>'
    '<rect x="150" y="92" width="40" height="36"/><path d="M170 92v12M160 92v8h20v-8"/>'
    '<rect class="l" x="194" y="100" width="32" height="28"/><path d="M210 100v28M194 112h32"/>'
    '<rect x="160" y="60" width="30" height="32"/><path d="M175 60v10"/>', "Online store and parcels")

# 09 Enterprise & SAP teams — glass tower + server rack, linked
S["ent"] = svg(
    '<path d="M30 128V26h60v102"/><path d="M30 26l30-12 30 12"/>'
    '<path d="M42 38h36M42 52h36M42 66h36M42 80h36M42 94h36M42 108h36M60 38v84"/>'
    '<rect x="130" y="56" width="44" height="72"/><path d="M130 74h44M130 92h44M130 110h44"/>'
    '<circle class="l" cx="164" cy="65" r="3"/><circle class="l" cx="164" cy="83" r="3"/><circle class="l" cx="164" cy="101" r="3"/><path d="M138 65h16M138 83h16M138 101h16"/>'
    '<path d="M90 70h40" stroke-dasharray="4 5"/>'
    '<rect class="l" x="184" y="78" width="42" height="50"/><path d="M190 90h30M190 100h22M190 110h26"/>', "Office tower and servers")

# ---- service groups
S["svc-ai"] = svg(
    '<rect x="44" y="24" width="152" height="90" rx="4"/><path d="M110 114l-6 14h32l-6-14"/>'
    '<rect class="l" x="60" y="38" width="76" height="22" rx="3"/><path d="M68 49h48"/><path d="M68 60l-4 8 10-8"/>'
    '<rect x="104" y="70" width="78" height="22" rx="3"/><path d="M114 81h54"/><path d="M174 92l4 8-10-8"/>', "Assistant chat on a screen")
S["svc-auto"] = svg(
    '<path d="M24 110h192"/><circle cx="40" cy="118" r="8"/><circle cx="200" cy="118" r="8"/><path d="M40 126h160"/>'
    '<rect x="56" y="86" width="26" height="24"/><rect class="l" x="104" y="86" width="26" height="24"/><rect x="152" y="86" width="26" height="24"/><path d="M152 98h26M165 86v24"/>'
    '<path d="M117 24v18"/><path d="M100 24h34"/><rect x="107" y="42" width="20" height="14"/><path d="M110 56l-4 14M124 56l4 14"/><path d="M106 70l6 6M128 70l-6 6"/>', "Conveyor and arm")
S["svc-vision"] = svg(
    '<path d="M24 20v56"/><path d="M24 34h20"/><path d="M44 26l60 14-6 22-60-14z"/><circle class="l" cx="98" cy="51" r="6"/>'
    '<path d="M104 54l70 40" stroke-dasharray="4 5"/><path d="M104 50l96 18" stroke-dasharray="4 5"/>'
    '<path d="M150 128V92h80v36M150 110h80"/><rect x="160" y="98" width="14" height="12"/><rect class="l" x="180" y="96" width="16" height="14"/><rect x="204" y="114" width="16" height="14"/>', "Camera watching shelves")
S["svc-data"] = svg(
    '<rect x="26" y="40" width="54" height="88"/><path d="M26 62h54M26 84h54M26 106h54"/><circle class="l" cx="70" cy="51" r="3"/><circle class="l" cx="70" cy="73" r="3"/><circle class="l" cx="70" cy="95" r="3"/><path d="M34 51h22M34 73h22M34 95h22"/>'
    '<rect x="104" y="28" width="112" height="76"/><path d="M128 104v24M192 104v24"/>'
    '<rect x="116" y="74" width="14" height="22"/><rect class="l" x="138" y="58" width="14" height="38"/><rect x="160" y="66" width="14" height="30"/><rect class="l" x="182" y="44" width="14" height="52"/>', "Server rack and chart board")
S["svc-research"] = svg(
    '<path d="M70 20v34l-26 58a10 10 0 0 0 9 16h54a10 10 0 0 0 9-16L90 54V20"/><path d="M62 20h36"/>'
    '<path class="l" d="M52 96h56l8 18a8 8 0 0 1-7 12H51a8 8 0 0 1-7-12z"/>'
    '<path d="M166 22l42 14v28c0 26-18 44-42 54-24-10-42-28-42-54V36z"/><path class="l" d="M166 36l28 9v19c0 18-12 30-28 38z"/><path d="M150 70l10 10 20-20"/>', "Flask and shield")
