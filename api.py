import requests

async def ip_sorgu(ip):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/ipsorgu.php?ip={ip}", timeout=10)
        return f"🌐 IP Sorgusu:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def gsm_to_tc(gsm):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/gsmtcprosorgu.php?gsm={gsm}", timeout=10)
        return f"📱 GSM → TC:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def tc_to_gsm(tc):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/tcgsmprosorgu.php?tc={tc}", timeout=10)
        return f"📱 TC → GSM:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def isim_sorgu(ad, soyad, il, ilce):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/adsoyadprosorgu.php?ad={ad}&soyad={soyad}&il={il}&ilce={ilce}", timeout=10)
        return f"🧑‍💼 İsim Sorgusu:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def hane_sorgu(tc):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/hanesorgu.php?tc={tc}", timeout=10)
        return f"🏠 Hane Sorgusu:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def adres_sorgu(tc):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/adressorgu.php?tc={tc}", timeout=10)
        return f"📍 Adres Sorgusu:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"

async def tc_sorgu(tc):
    try:
        r = requests.get(f"https://api.ondex.uk/ondexapi/tcprosorgu.php?tc={tc}", timeout=10)
        return f"🇹🇷 TC Bilgisi:\n```{r.text}```"
    except Exception as e:
        return f"❌ Hata: {str(e)}"
