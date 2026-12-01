"""TIL: xabar inglizchada yozilganini taxminiy aniqlaydi (ritm.py uchun).
Oddiy so'zlar sanog'iga asoslangan, tashqi kutubxona kerak emas.
"""
import re

_EN = set("""the a an is are was were be been i you he she it we they me my your
to of in on at for with and but or not do does did have has had will would can
could what how why when where who this that there just so very really about
like want think know feel today yesterday tomorrow going im i'm don't dont
thanks thank good morning night please yes no ok okay hello hi hey
""".split())

_UZ = set("""men sen siz u biz bu shu va bilan uchun nima qanday qachon qayerda
nega yo'q yoq ha bor emas edi ekan lekin yana juda hozir bugun kecha ertaga
yaxshi mayli rahmat salom qalay bo'ldi kerak mumkin menga senga sizga ham endi
keyin avval qilib qildim bo'lsa deb degan nimaga qaysi
""".split())


def is_english(text):
    """True: xabar aniq ingliz tilida (kamida 2 ta inglizcha so'z, o'zbekchadan ko'p)."""
    words = re.findall(r"[a-zA-Z']+", (text or "").lower())
    if len(words) < 2:
        return False
    en = sum(1 for w in words if w in _EN)
    uz = sum(1 for w in words if w in _UZ)
    return en >= 2 and en > uz
