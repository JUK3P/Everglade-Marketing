import pathlib


def patch(path, pairs):
    p = pathlib.Path(path)
    s = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in s:
            raise SystemExit("Missing text in " + path + ": " + old[:60])
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")


patch("script.js", [
    (
        "// Every valid promo code. A visitor can add more than one code to an inquiry.\n"
        "// Each valid code counts in the same \"codeApplies\" total.\n",
        "// Every valid promo code. One code applies to an inquiry.\n"
        "// A new valid code replaces the code applied before.\n"
        "// Each valid code counts in the same \"codeApplies\" total.\n",
    ),
    (
        "You can add more than one code.\";\n",
        "A new code replaces the code you applied before.\";\n",
    ),
    (
        "            ? \"Enter another promo code to add it.\"\n",
        "            ? \"Enter a new promo code to replace code \" + appliedPromoCodes[0].code + \".\"\n",
    ),
    (
        "            message.textContent = \"Code \" + match.code + \" is already added.\";\n"
        "            message.classList.add(\"is-error\");\n"
        "            message.classList.remove(\"is-success\");\n"
        "        } else {\n"
        "            appliedPromoCodes.push({ code: match.code, type: match.type, value: match.value });\n"
        "            input.value = \"\";\n"
        "            renderAppliedPromoCodes();\n"
        "            message.textContent = \"Code accepted — \" + promoDealText(match) + \".\";\n",
        "            message.textContent = \"Code \" + match.code + \" is already applied.\";\n"
        "            message.classList.add(\"is-error\");\n"
        "            message.classList.remove(\"is-success\");\n"
        "        } else {\n"
        "            const previous = appliedPromoCodes.length ? appliedPromoCodes[0].code : \"\";\n"
        "            appliedPromoCodes = [{ code: match.code, type: match.type, value: match.value }];\n"
        "            input.value = \"\";\n"
        "            renderAppliedPromoCodes();\n"
        "            message.textContent = \"Code accepted — \" + promoDealText(match) + \".\" +\n"
        "                (previous ? \" It replaces code \" + previous + \".\" : \"\");\n",
    ),
    (
        "                message.textContent = appliedPromoCodes.length\n"
        "                    ? \"Code \" + code + \" removed. Codes added: \" + promoCodesText() + \".\"\n"
        "                    : \"Code \" + code + \" removed. \" + promoHelpText();\n",
        "                message.textContent = \"Code \" + code + \" removed. \" + promoHelpText();\n",
    ),
])

patch("index.html", [
    (
        "<script src=\"script.js?v=13\" defer></script>\n",
        "<script src=\"script.js?v=14\" defer></script>\n",
    ),
    (
        "<label for=\"promo-code\">Promo codes</label>\n",
        "<label for=\"promo-code\">Promo code</label>\n",
    ),
    (
        "                                Add code\n",
        "                                Apply code\n",
    ),
])

print("Patched")
