from pathlib import Path

root = Path("NEXUS/app/src/main/java/com/nexus/app")
if not root.exists():
    raise SystemExit(f"Android source directory not found: {root}")

palette = {
    "0xFF0B0C0F": "0xFF0B0F14",
    "0xFF17191F": "0xFF141B24",
    "0xFF30333B": "0xFF2B3948",
    "0xFF9296A1": "0xFF91A1B1",
    "0xFFE7E8EC": "0xFFEDF3F8",
    "0xFF9BBBC8": "0xFFA78BFA",
    "0xFF9EBDAA": "0xFF34D399",
    "0xFFC58F91": "0xFFFB7185",
    "0xFF53616A": "0xFF263748",
}

updated = 0
for path in root.rglob("*.kt"):
    source = path.read_text(encoding="utf-8")
    original = source
    for old, new in palette.items():
        source = source.replace(old, new)

    old_chart = """values.forEach { v ->
            Box(Modifier.weight(1f).fillMaxHeight(v.toFloat()/max).background(Brush.verticalGradient(listOf(Accent,Color(0xFF263748))),RoundedCornerShape(topStart=8.dp,topEnd=8.dp)))
        }"""
    new_chart = """values.forEachIndexed { index, v ->
            val barColor = listOf(
                Color(0xFFA78BFA),
                Color(0xFF38BDF8),
                Color(0xFF34D399),
                Color(0xFFF59E0B),
                Color(0xFF7C9CFF)
            )[index % 5]
            Box(
                Modifier.weight(1f)
                    .fillMaxHeight(v.toFloat() / max)
                    .background(
                        Brush.verticalGradient(listOf(barColor, barColor.copy(alpha = 0.48f))),
                        RoundedCornerShape(topStart = 8.dp, topEnd = 8.dp)
                    )
            )
        }"""
    source = source.replace(old_chart, new_chart)

    if source != original:
        path.write_text(source, encoding="utf-8")
        updated += 1

if updated == 0:
    raise SystemExit("No Compose Kotlin files were updated. Check source paths and palette.")
print(f"Applied Premium Slate palette to {updated} Kotlin source files.")
