"""مولّد تلقائياً — مكتبة metatensor_torch لـ APL.

مكتبة metatensor_torch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية metatensor_torch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

METATENSOR_TORCH_FUNCS = {
    "ميتاتينسور_تورتش_وتيلس_فيرسيون": "metatensor_torch.utils.Version",
    "ميتاتينسور_تورتش_يو_حمّل": "metatensor_torch.io.load",
    "ميتاتينسور_تورتش_يو_حمّل_بلوك": "metatensor_torch.io.load_block",
    "ميتاتينسور_تورتش_يو_حمّل_لابيلس": "metatensor_torch.io.load_labels",
    "ميتاتينسور_تورتش_يو_ساف": "metatensor_torch.io.save",
}

METATENSOR_TORCH_CONSTS = {
    "ميتاتينسور_تورتش_HAS_ميتاتينسور_وبيراتيونس": "metatensor_torch.HAS_METATENSOR_OPERATIONS",
    "ميتاتينسور_تورتش_TYPE_تشيكينج": "metatensor_torch.TYPE_CHECKING",
}

IMPORT_MODULES = ['metatensor_torch', 'metatensor_torch.io', 'metatensor_torch.utils']
IMPORT_CHECK = r"(?<![\w.])(?:metatensor_torch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

METATENSOR_TORCH_HELP = [
    "# metatensor_torch - مكتبة metatensor_torch للغة APL",
]

_METATENSOR_TORCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _metatensor_torch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in METATENSOR_TORCH_CONSTS:
        return METATENSOR_TORCH_CONSTS[word]
    if word in METATENSOR_TORCH_FUNCS:
        return METATENSOR_TORCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def METATENSOR_TORCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _METATENSOR_TORCH_TOKEN.sub(_metatensor_torch_replace, text)
