# ==========================================
# S49 V32 | SEÇİLİ AL + S49 FIRSAT | V12 YERİNE KARŞILAŞTIRMA BOTU
# Amaç: +%5 yapanların ortak güç yapısını bilgi/puan olarak kullanmak; iyi adayları sert eşiklerle boğmamak.
# AL/SAT yalnızca tarayıcı sinyali ve bilgilendirme etiketidir; emir, pozisyon ve zarar-kes takibi yoktur.
# AL Rejim / Seçicilik verisi arka planda toplanır; günlük Telegram raporu gönderilmez.
# Üç günlük keşif raporu, mesaj başlıklarını zirve getirilerine göre ayrıca karşılaştırır.
# Aynı coinin aktif 3 saatlik AL takibi bitmeden ikinci AL mesajı gönderilmez.
# V24: Gerçek Telegram mesajlarında kısa (+%5/+%7) neden ve kombinasyon başarısını ölçer.
# V24: 48 saatlik raporda başlıkları, istikrarlı/sönen +%20 ayrımını ve uzun nedenleri ayrı ölçer.
# V24: Yanlış-eleme ve uzun-koşucu kuralları yalnız gölgede seri doğrular; AL kapılarını değiştirmez.
# V25: ATH Benzeri tek başına Telegram AL kapısı değildir; arka planda ve raporlarda izlenir.
# V25: ATH adayı başka canlı kapıyı da geçerse o kapının başlığıyla mesajlanabilir.
# V26: Başlık/neden başarısı yalnız gerçek Telegram AL fiyatı ve saatinden ölçülür.
# V26: Gerçek mesajlar sinyal_event_id ile tekilleştirilir; piyasa rejimi ayrıca raporlanır.
# V26: Güçlü kısa momentum + Momentum Bloğu + basamaklı trend profili yalnız gölgede sınanır.
# V27: Gerçek AL'ları 5 ve 10 dakika sonra fiyat/havuz/momentum açısından yeniden ölçer.
# V27: Teyit sonuçları yalnız gölgededir; canlı AL kapısını veya Telegram mesajını değiştirmez.
# V28: V12'nin AL dediği fakat S49'un mesajlamadığı adaylar 5 dakika kalıcı kuyrukta bekler.
# V28: Fiyat, teknik havuz, pozitif 3/5dk momentum ve risk teyidi sürerse ayrı kurtarma mesajı verir.
# V29: V12 Kurtarma Telegram/AL üretmez; geçen ve reddedilen adayları teyit fiyatından 3 saat izler.
# V29: Rapor kazanan koruma, yanlış eleme ve gölge onay başarılarını ayrı gösterir.
# V30: Coin-BTC ve Coin-Piyasa 60dk ayrışması birlikte güçlüyse tek +5 kalite bonusu verir.
# V30: Bu bonus H=BEKLE/SAT kararını AL'a çevirmez; risk ve canlı mesaj kapıları korunur.
# V30: İlk gölge gözlem ile gerçek Telegram AL arasındaki gecikme/yükseliş aynı event id ile ölçülür.
# V30: H=BEKLE + BTC/momentum erken adaylarında 5dk fiyat koruma yalnız gölgede sınanır.
# V30: Geç kalma/kovalama veto bantları raporlanır; canlı Telegram'ı otomatik değiştirmez.
# V31: İlk teknik gölge gözleminden sonraki %2 yükseliş bandı yalnız gölgede ölçülür.
# V31: Bu bant Telegram AL mesajını engellemez; varsayımsal kazanan koruma/yanlış eleme raporlanır.
# V31: Başlık/neden başarıları yalnız gerçek Telegram fiyatı ve event-id kaydından hesaplanır.
# V31.1: Piyasa Ara Durumu, tam piyasa taramasında BTC + piyasa genişliğini ölçer.
# V31.1: Bilgilendirme mesajı AL kapısını değiştirmez; 3/6 saat doğruluğu raporlanır.
# V31.2: Doğrulanmış zayıf rejimde göreceli liderlere gerçek Düşen Piyasa
# Fırsatı mesajı gönderir; +%2/+%3/+%5 sonucu normal V31'den ayrı raporlanır.
# V31.3: ADX + Genel Güç/Devam haftalık bulgusu yalnız gölgede sınanır;
# canlı AL puanını veya kapılarını değiştirmez, sonuçları 3 günlük raporda ayrılır.
# V31.4: Kod Genel Güç ≥63.70 tüm rejimlerde tek +5 kalite desteğidir.
# Hacim hızlanması bilgi/neden olarak kalır fakat Önemli neden 3/5'e sayılmaz.
# V32: S49 Fırsat ve Seçili AL yolları karşılaştırmalı öğrenme için korunur.
# V32.1: İstenirse S49_RAPOR_MODU=1 ile bütün canlı coin/hedef mesajları
# susturulur; keşif, başarı ve uzun-trend raporları çalışmaya devam eder.
# V32.3: Canlı Telegram yalnız 💎 S49 Üst Düzey Fırsat içindir. Seçili AL,
# normal S49 Fırsat ve diğer başlıklar üç saat gölgede ölçülür. Üst düzey;
# Kod Genel + ADX + Genel/Devam + Kod Kalitesi birleşimiyle seçilir.
# Taban: main (21).py
# Teknik radar + 1-3-5-10 dk erken yakalama
# Giris/Devam skorları sadece bilgi, AL için veto DEGIL
# Fast Scan V1: 60 sn hızlı ön tarama + 5 dk tam tarama
# AL Relax V1: normal AL için ADX 27 / AI 80
# Kod Önerisi V52: 3dk/5dk momentum + S49'a özel Kod Öneri Kalitesi katmanı
# 3 Günlük Keşif Motoru: ilk rapor 06.10.2026 08:00 TR; sonra her 3 günde bir 08:00.
# V11, V12 Hybrid ve Main13 kurallarının aynı veride AL diyeceği adayları
# Telegram'a göndermeden etiketler; AL olan/olmayan güçlü teknik adayları 3 saat izler;
# +%5 yapan, %1-5 gidip sönen ve zayıf kalan grupları karşılaştırır.
# 09.10.2026 raporu: 5dk bonus eşiği 0.32; Kalıcılık=100 bonusu kaldırıldı.
# H=BEKLE + BTC farkı/momentum profili yalnız gölgede ölçülür, mesaj üretmez.
# Tekli eşik + ikili kombinasyon + rejim + en çok güçlenen coin profili üzerinden
# KOD ÖNERİSİ üretir; kodu otomatik değiştirmez.
# Not: V11 Genel Güç eşiği körlemesine taşınmadı; S49 kendi ölçeğinde normalize edilerek kalite katmanına alındı.
# Final Cleanup / Core Candidate Scanner
# Candidate thresholds synced with latest working Coin Radar
# ==========================================

import os
import time
import json
import requests
import feedparser
import statistics


BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()

# TEK BOT DÜZENİ
# S49 varsayılan olarak seçici canlı modda çalışır: Telegram'a yalnız Üst Düzey
# Fırsat çıkar. Railway'de S49_RAPOR_MODU=1 verilirse bütün canlı adaylar susar.
S49_RAPOR_MODU = False  # V61 sade canlı mod
S49_RAPOR_KAYIT_TIPI = "s49_rapor_adayi"
S49_ALT_YOL_GOLGE_KAYIT_TIPI = "s49_alt_yol_golge"

CHAT_IDS = [2097448038, 860235800]

TARAMA_SURESI = 60
KAR_TAKIP_SURESI = 15          # Açık AL sinyallerinde +%5 kontrolü
TAM_TARAMA_DONGUSU = 5          # 5 x 60 sn = yaklaşık 5 dk
HIZLI_HAREKET_ESIGI = 0.40      # 1 dakikalık fiyat değişimi %0.40+ ise hemen derin analiz
son_fiyatlar = {}
# Fast Scan V2: her coin icin son birkac ticker fiyatini API cagrisi yapmadan hafizada tut.
# Boylece tek dakikada %0.40 sicramayan ama 3-5 dakikada basamakli hizlanan hareketler de gorulur.
son_ticker_gecmisi = {}
TICKER_GECMIS_UZUNLUK = 16
tarama_sayaci = 0
SON_PIYASA_MEDYAN_60 = 0.0  # Son tam taramadaki TRY coinleri 60dk medyanı

# Early Capture V1: önceki taramadaki hızlanmayı ölçmek için hafıza.
onceki_tarama = {}

# Kalıcılık V1: yalnızca bilgi amaçlıdır; Radar/AL filtrelerini DEĞİŞTİRMEZ.
kalicilik_gecmisi = {}
KALICILIK_GECMIS_UZUNLUK = 5

# Çoklu Güç Havuzu:
# Güçlenme işareti veren coin 5 dakika boyunca, 1 dk fiyat hareketi %0.40 altında kalsa bile izlenir.
guc_izleme_havuzu = {}
GUC_IZLEME_SURESI = 5 * 60

# Aynı kararın tekrar Telegram gönderimini engeller.
son_ai_kararlar = {}

# =========================
# V57 KARAR IZİ / NEDEN ALINMADI
# Her aday için RADAR'ın neden AL verdiğini veya Telegram'a neden gitmediğini Railway loguna yazar.
# Telegram mesaj sayısını artırmaz.
# =========================
def al_karar_izi(symbol, asama, sonuc, **m):
    try:
        parcalar = [f"[AL KARAR] {symbol}", f"aşama={asama}", f"sonuç={sonuc}"]
        for k, v in m.items():
            if v is None:
                continue
            if isinstance(v, float):
                parcalar.append(f"{k}={v:.3f}")
            else:
                parcalar.append(f"{k}={v}")
        print(" | ".join(parcalar))
    except Exception as e:
        print(f"[AL KARAR LOG HATA] {symbol}: {e}")

# V52+ KOD ÖNERİ KALİTESİ
# Rapor bulguları seçicilik/öncelik puanına eklenir; tekil eşikler sert veto değildir.
# Kod Genel Güç tüm rejimlerde tek bonus; eski güçlü-rejim eşiği yalnız rapor referansıdır.
KOD_ONERI_KALITE_MIN = 76.0
KOD_ONERI_D3_ESIK = 0.31
KOD_ONERI_D5_ESIK = 0.32
# 0.32 teyit/bonus eşiğidir; Momentum Bloğu tam puan ölçeği 0.50'de kalır.
# Böylece rapor önerisi mesajları bir anda aşırı çoğaltmaz.
KOD_ONERI_D5_TAM_PUAN_ESIK = 0.50
KOD_ONERI_MOMENTUM_ESIK = 55.87
KOD_ONERI_GENEL_ESIK_TUM = 63.70
KOD_ONERI_GENEL_ESIK_GUCLU = 65.50
# Yalnız raporlama için korunur; artık kalite puanı/bonusu üretmez.
KOD_ONERI_KALICILIK_BANT_ESIK = 100.0
KOD_ONERI_LIDER_D3_BONUS = 5.0

# 18.10.2026 Assistant haftalık raporu: iki 60dk ayrışma alanı aynı aileyi
# ölçtüğü için ayrı ayrı puanlanmaz. İkisi birlikte geçerse yalnız tek bonus.
REL60_BTC_ESIK = 2.16
REL60_PIYASA_ESIK = 2.19
REL60_BIRLESIK_BONUS = 5.0

# 31.10.2026: Genel/Devam aynı yönde ikinci kez doğrulandı. Aynı güç ailesi
# oldukları için OR ile yalnız tek +5 canlı kalite desteği üretirler. ADX ise
# tek başına ayırmadığından gölgede ölçülmeye devam eder.
HAFTALIK_GOLGE_ADX_ESIK = 33.66
HAFTALIK_GOLGE_GENEL_ESIK = 83.69
HAFTALIK_GOLGE_DEVAM_ESIK = 71.20
HAFTALIK_GUC_BONUS = 5.0

# DÜŞEN PİYASA FIRSATI — yalnız gölge yoludur; Telegram üretmez.
# Yalnız 30 dakika doğrulanmış Zayıf/Çok Zayıf rejimde; piyasadan güçlü ayrışan
# ve kısa tepkiyi 3dk+5dk ile doğrulayan coinler için çalışır.
DUSEN_PIYASA_MIN_BTC_REL60 = 2.16
DUSEN_PIYASA_MIN_PIYASA_REL60 = 2.19
DUSEN_PIYASA_MIN_D3 = 0.05
DUSEN_PIYASA_MIN_D5 = 0.05
DUSEN_PIYASA_MIN_TEPKI = 0.35
DUSEN_PIYASA_MIN_RADAR = 45.0
DUSEN_PIYASA_MIN_DEVAM = 55.0
DUSEN_PIYASA_MIN_HACIM = 1.15
DUSEN_PIYASA_YANLIS_ESIK = -1.5

# 09.10.2026 üç günlük raporunda, BTC'den ayrışma ile kısa momentumun
# birlikte olması +%5 yapanları yaklaşık %35-37 düzeyinde ayırdı.
# Tek birleşik bonus kullanılır; aynı ilişkili veriler üst üste puanlanmaz.
BTC_MOM_MIN_BTC_FARK3 = 3.08
BTC_MOM_MIN_MOMENTUM_BLOK = 50.0
BTC_MOM_MIN_RADAR = 54.90
BTC_MOM_BIRLESIK_BONUS = 5.0

# ATH BENZERİ MESAJ KAPISI
# 04.10.2026 gözlemi: ATH güçlü profil + yüksek hacim + yüksek teknik kaliteyle
# devam etti; STRK düşük hacimle dik hareketin ardından AL verdi ve geri çekildi.
# Bu eşikler yalnız Telegram AL mesajını süzer. Keşif havuzu bütün adayları izler.
ATH_MIN_HACIM = 3.0
ATH_MIN_RADAR = 85.0
ATH_MIN_AI = 90.0
ATH_MIN_KOD_KALITE = 85.0
ATH_MIN_ADX = 30.0
ATH_MAX_1SAAT = 8.0
ATH_MAX_3SAAT = 12.0
ATH_MAX_24SAAT = 30.0

# GMT TİPİ GÜÇLÜ ERKEN UYARI KAPISI
# Radar/ADX henüz ATH seviyesine çıkmadan; yüksek hacim, göreceli güç,
# devam ve kalıcılık birlikte güçlüyse kaliteli erken AL korunur.
GUCLU_ERKEN_MIN_HACIM = 8.0
GUCLU_ERKEN_MIN_RADAR = 70.0
GUCLU_ERKEN_MIN_AI = 89.0
GUCLU_ERKEN_MIN_DEVAM = 72.0
GUCLU_ERKEN_MIN_KALICILIK = 90.0
GUCLU_ERKEN_MIN_ADX = 28.0
GUCLU_ERKEN_MIN_ANA_NEDEN = 4

# V11 RLC TİPİ GÖRECELİ LİDER KAPISI
# Düşük/orta hacimle sakin başlayan; buna rağmen BTC ve piyasa belirgin
# zayıfken ikisinden de güçlü ayrışan, teknik yapısı temiz adayları korur.
# Tek bir coine özel değildir; sonucu 3 günlük keşif raporunda ayrıca ölçülür.
GORECELI_LIDER_MIN_HACIM = 1.15
GORECELI_LIDER_MIN_RADAR = 55.0
GORECELI_LIDER_MIN_AI = 80.0
GORECELI_LIDER_MIN_DEVAM = 60.0
GORECELI_LIDER_MIN_KALICILIK = 75.0
GORECELI_LIDER_MIN_ADX = 25.0
GORECELI_LIDER_MIN_BTC_60 = 2.0
GORECELI_LIDER_MIN_PIYASA_60 = 2.0
GORECELI_LIDER_MIN_ANA_NEDEN = 2

# BAT TİPİ MİKRO ERKEN UYARI KAPISI
# Düşük Radar/hacimde bile 1-3-5dk ivmesi belirgin, RSI sağlıklı ve teknik yapı
# temizse hareketin başını korur. Güçleniyor profiline uygulanmaz.
MIKRO_ERKEN_MIN_HACIM = 1.15
MIKRO_ERKEN_MIN_RADAR = 30.0
MIKRO_ERKEN_MIN_AI = 80.0
MIKRO_ERKEN_MIN_DEVAM = 55.0
MIKRO_ERKEN_MIN_KALICILIK = 70.0
MIKRO_ERKEN_MIN_ADX = 25.0
MIKRO_ERKEN_MIN_D1 = 0.80
MIKRO_ERKEN_MIN_D3 = 1.20
MIKRO_ERKEN_MIN_D5 = 0.80
MIKRO_ERKEN_MIN_ANA_NEDEN = 3

# V DÖNÜŞ TEYİDİ - mum rengi/sayısı kullanılmaz.
V_MIN_DUSUS = 1.50
V_MIN_TOPARLANMA = 1.00
V_MIN_GERI_ALIM = 55.0
V_MAX_DIP_YASI_DK = 8
V_MIN_HACIM_ORANI = 0.90
V_MIN_AI = 76.0
V_MIN_DEVAM = 55.0
V_MIN_KALICILIK = 65.0
V_MIN_ADX = 24.0
V_MIN_ANA_NEDEN = 2

# DENGELİ SEÇİLİ AL - özel dört kalıba tam uymayan kaliteli H-AL'ları korur.
# Mutlak hacim alt sınırı kaldırıldı. 3 günlük sonuçlarda yüksek mutlak hacim
# geç kalmış hareketlerle birlikte görülürken, hacim hızlanması daha faydalıydı.
# Hacim hızlanması Momentum Bloğu üzerinden kaliteye katkı vermeye devam eder.
SECILI_AL_MIN_RADAR = 60.0
SECILI_AL_MIN_AI = 82.0
SECILI_AL_MIN_DEVAM = 60.0
SECILI_AL_MIN_KALICILIK = 75.0
SECILI_AL_MIN_ADX = 27.0
SECILI_AL_MIN_ANA_NEDEN = 3

# V32 S49 FIRSAT - S49'u V11 kadar gevşetmeden sessizliği azaltan ikinci yol.
# H motorunun ilk AL kararı zorunludur; özel mesaj kapıları ve Kod Kalitesi 76
# bu yol için sert veto değildir. Raporlarda Seçili AL'dan ayrı ölçülür.
S49_FIRSAT_MIN_GENEL = 63.70
S49_FIRSAT_MIN_DEVAM = 71.20
S49_FIRSAT_MIN_ANA_NEDEN = 2

# S49 Fırsat içindeki en güçlü alt sınıf. Yeni AL üretmez; yalnız zaten
# S49 Fırsat kapısını geçen mesajları kalite bileşenlerine göre ayırır.
S49_UST_MIN_KOD_KALITE = 76.0
S49_UST_MIN_KOD_GENEL = 63.70
S49_UST_MIN_DEVAM = 53.40
S49_UST_MIN_ADX = 33.66
S49_UST_MIN_GENEL = 83.69
S49_UST_GUCLU_DEVAM_ESIK = 2.0

# AL Rejim / Seçicilik Öğrenmesi
# AL öğrenme verisini Railway Volume varsa kalıcı alanda tut.
# AL_OGRENME_DOSYA env ile özel yol verilmişse onu kullanır.
_RAILWAY_VOLUME = os.getenv("RAILWAY_VOLUME_MOUNT_PATH", "").strip()
_AL_DEFAULT_DIR = _RAILWAY_VOLUME if _RAILWAY_VOLUME else "."
AL_OGRENME_DOSYA = os.getenv("AL_OGRENME_DOSYA", os.path.join(_AL_DEFAULT_DIR, "s49_v31_al_ogrenme_rejim.json"))
AL_OGRENME_SURESI = 3 * 60 * 60
AL_BILDIR_HEDEFLER = (3.0, 5.0, 7.0, 10.0, 15.0, 20.0, 30.0, 40.0, 50.0)
AL_BILDIR_SURESI = 48 * 60 * 60
AL_YANLIS_SINYAL_ESIK = -2.5
# V27 iki aşamalı teyit yalnız karşı-olgusal ölçümdür. Mevcut AL mesajı bekletilmez.
TEYIT_5DK_SANIYE = 5 * 60
TEYIT_10DK_SANIYE = 10 * 60
TEYIT_OLCUM_GECIKME_TOLERANSI = 3 * 60
TEYIT_5DK_FIYAT_TABANI = -0.75
TEYIT_10DK_FIYAT_TABANI = -1.00

# V12 KURTARMA TEYİDİ
# V12 kuralları doğrudan S49'a taşınmaz. Yalnız V12 gölge AL + S49 mesaj dışı
# adayları 5 dakika sonra ikinci kez doğrulanır. +%5'e yaklaşmış hareket kovalanmaz.
V12_KURTARMA_BEKLEME = 5 * 60
V12_KURTARMA_GECIKME_TOLERANSI = 3 * 60
V12_KURTARMA_MIN_GETIRI = -0.75
V12_KURTARMA_MAX_GETIRI = 4.00
# Aynı hareketi art arda bağımsız başarı gibi saymamak için coin başına 6 saat.
V12_KURTARMA_YENIDEN_ADAY_SURESI = 6 * 60 * 60
V12_KURTARMA_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v12_kurtarma_golge_v31.json")
V12_KURTARMA_GOLGE_IZLEME = 3 * 60 * 60
SINYAL_SIRA_PENCERE = 24 * 60 * 60
SINYAL_SIRA_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_sinyal_sira.json")
REJIM_RAPOR_ARALIGI = 24 * 60 * 60
SON_REJIM_RAPOR_ZAMANI = time.time()

# 3 GÜNLÜK +%5 YAKALAMA BAŞARI RAPORU
# İlk ortak rapor: 06.10.2026 08:00 (Türkiye saati, UTC+3).
# Sonraki raporlar her 3 günde bir yine 08:00'de planlanır.
YUZDE5_RAPOR_ARALIGI = 3 * 24 * 60 * 60
S49_ILK_3GUN_RAPOR_TS = 1791262800.0  # 2026-10-06 05:00 UTC = 08:00 TR
YUZDE5_RAPOR_ETIKETI = (
    "BTCTÜRK SİNYAL 49 — V32 RAPOR MODU"
    if S49_RAPOR_MODU
    else "BTCTÜRK SİNYAL 49 — V56 TEYİTLİ + ELİT / ÜST DÜZEY"
)
_YUZDE5_META_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_yuzde5_basariraporu.json")

# 3 GÜNLÜK KEŞİF / KOD GELİŞTİRME MOTORU
KESIF_RAPOR_ARALIGI = 3 * 24 * 60 * 60
KESIF_IZLEME_SURESI = 3 * 60 * 60
KESIF_ORNEKLEME_ARALIGI = 30 * 60   # aynı coin için en fazla 30 dk'da bir yeni gözlem
KESIF_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_guc_kesif_3gun.json")
KESIF_META_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_guc_kesif_meta.json")
KESIF_MAX_KAYIT = 4000

# H=BEKLE + BTC/momentum erken adaylarında yalnız gölgede 5dk fiyat koruma.
ERKEN_5DK_BEKLEME = 5 * 60
ERKEN_5DK_GECIKME_TOLERANSI = 3 * 60
ERKEN_5DK_FIYAT_TABANI = -0.75
GEC_KALMA_VETO_BANTLARI = (1.0, 2.0, 3.0, 4.0, 5.0)
# V30 raporunda <=%2 bandı ilk kazananların %100'ünü korurken yanlışların
# %50'sini elemişti. V31 bu eşiği V12'nin yerine çalışan ayrı botta canlı sınar.
GEC_KALMA_CANLI_MAX_GETIRI = 2.0

# V19 UZUN TREND / BÜYÜK HAREKET KEŞFİ
# AL üretmez ve Telegram seçimini değiştirmez. Bütün uygun TRY coinlerini
# 12 saatte bir başlangıç özellikleriyle kaydeder, 48 saat gölge izler.
UZUN_KESIF_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_uzun_trend_48s.json")
UZUN_META_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_uzun_trend_meta.json")
UZUN_IZLEME_SURESI = 48 * 60 * 60
UZUN_ORNEKLEME_ARALIGI = 12 * 60 * 60
UZUN_RAPOR_ARALIGI = 7 * 24 * 60 * 60
UZUN_ILK_RAPOR_TS = 1791782100.0  # 12.10.2026 08:15 Türkiye saati
UZUN_MAX_KAYIT = 12000
UZUN_HEDEFLER = (5, 10, 20, 40, 60, 70)
UZUN_UFUKLAR = ((3, 3 * 60 * 60), (5, 5 * 60 * 60), (12, 12 * 60 * 60), (24, 24 * 60 * 60), (48, 48 * 60 * 60))

# PİYASA ARA DURUMU
# Canlı AL kararından tamamen ayrıdır. Rejim en az 30 dakika aynı yönde
# kaldığında veya 10:00/15:00/21:00 Türkiye saati durum penceresinde mesajlanır.
PIYASA_ARA_DOSYA = os.path.join(_AL_DEFAULT_DIR, "s49_v31_piyasa_ara_durum.json")
PIYASA_REJIM_DOGRULAMA = 30 * 60
PIYASA_REJIM_DEGISIM_COOLDOWN = 3 * 60 * 60
PIYASA_DURUM_SAATLERI = (10, 15, 21)
PIYASA_ARA_MAX_OLCUM = 240


def _piyasa_ara_yukle():
    varsayilan = {
        "aday_rejim": "",
        "aday_baslangic": 0.0,
        "onayli_rejim": "",
        "son_mesaj": 0.0,
        "gonderilen_slotlar": [],
        "olcumler": [],
    }
    try:
        if os.path.exists(PIYASA_ARA_DOSYA):
            with open(PIYASA_ARA_DOSYA, "r", encoding="utf-8") as f:
                veri = json.load(f)
            if isinstance(veri, dict):
                varsayilan.update(veri)
    except Exception as e:
        print("Piyasa ara durum dosyası okunamadı:", e)
    return varsayilan


PIYASA_ARA_DURUM = _piyasa_ara_yukle()


def _piyasa_ara_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(PIYASA_ARA_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        PIYASA_ARA_DURUM["olcumler"] = list(PIYASA_ARA_DURUM.get("olcumler", []))[-PIYASA_ARA_MAX_OLCUM:]
        PIYASA_ARA_DURUM["gonderilen_slotlar"] = list(PIYASA_ARA_DURUM.get("gonderilen_slotlar", []))[-30:]
        with open(PIYASA_ARA_DOSYA, "w", encoding="utf-8") as f:
            json.dump(PIYASA_ARA_DURUM, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Piyasa ara durum dosyası yazılamadı:", e)


def _piyasa_ara_rejim_hesapla(btc_d, deg1ler, deg3ler, deg24ler):
    """BTC ve piyasa genişliğinden açıklanabilir bir ara rejim üretir."""
    if len(deg3ler) < 10:
        return None

    med1 = statistics.median(deg1ler) if deg1ler else 0.0
    med3 = statistics.median(deg3ler)
    med24 = statistics.median(deg24ler) if deg24ler else 0.0
    poz3 = sum(1 for x in deg3ler if x > 0) / len(deg3ler) * 100.0
    btc1 = float(btc_d.get("1s", 0) or 0)
    btc3 = float(btc_d.get("3s", 0) or 0)
    btc24 = float(btc_d.get("24s", 0) or 0)

    stres = 0
    stres += 2 if med3 <= -1.0 else 0
    stres += 2 if poz3 <= 30.0 else 0
    stres += 1 if btc3 <= -1.5 else 0
    stres += 1 if med24 <= -3.0 else 0
    stres += 1 if btc24 <= -3.0 else 0
    stres += 1 if med1 <= -0.35 else 0

    guc = 0
    guc += 2 if med3 >= 1.0 else 0
    guc += 2 if poz3 >= 65.0 else 0
    guc += 1 if btc3 >= 1.0 else 0
    guc += 1 if med24 >= 2.0 else 0
    guc += 1 if med1 >= 0.30 else 0

    if stres >= 5:
        rejim = "Çok Zayıf"
    elif stres >= 3:
        rejim = "Zayıf"
    elif guc >= 4:
        rejim = "Güçlü"
    else:
        rejim = "Yatay"

    return {
        "rejim": rejim,
        "med1": round(med1, 3),
        "med3": round(med3, 3),
        "med24": round(med24, 3),
        "poz3": round(poz3, 1),
        "btc1": round(btc1, 3),
        "btc3": round(btc3, 3),
        "btc24": round(btc24, 3),
        "stres": stres,
        "guc": guc,
        "coin_sayisi": len(deg3ler),
    }


def _piyasa_ara_mesaj(m):
    rejim = str(m.get("rejim", "Yatay"))
    if rejim == "Çok Zayıf":
        ikon, gorunum = "🩸", "Toparlanma teyidi yok; zayıflığın kısa vadede sürme ihtimali yüksek."
    elif rejim == "Zayıf":
        ikon, gorunum = "🔴", "Piyasa baskı altında; kalıcı toparlanma teyidi gelene kadar seçici olmak gerekir."
    elif rejim == "Güçlü":
        ikon, gorunum = "🟢", "Piyasa genişliği olumlu; yine de hızlı yükselen coinlerde geç kalma riski korunuyor."
    else:
        ikon, gorunum = "🟡", "Yön karışık; güçlü ve zayıf coinler ayrışıyor, genel teyit henüz net değil."
    dusen_oran = 100.0 - float(m.get("poz3", 0) or 0)
    return (
        f"{ikon} PİYASA ARA DURUMU — {rejim.upper()}\n"
        f"• Coinlerin %{dusen_oran:.0f}'i son 3 saatte negatif\n"
        f"🧭 Görünüm: {gorunum}"
    )


def piyasa_ara_durum_degerlendir(btc_d, deg1ler, deg3ler, deg24ler, fiyatlar, simdi=None):
    """Yalnız tam taramada çağrılır; AL kapısına hiçbir değer döndürmez."""
    simdi = float(simdi or time.time())
    m = _piyasa_ara_rejim_hesapla(btc_d, deg1ler, deg3ler, deg24ler)
    if not m:
        return

    rejim = m["rejim"]
    if str(PIYASA_ARA_DURUM.get("aday_rejim", "")) != rejim:
        PIYASA_ARA_DURUM["aday_rejim"] = rejim
        PIYASA_ARA_DURUM["aday_baslangic"] = simdi
        _piyasa_ara_kaydet()
        return

    aday_suresi = simdi - float(PIYASA_ARA_DURUM.get("aday_baslangic", simdi) or simdi)
    if aday_suresi < PIYASA_REJIM_DOGRULAMA:
        return

    onceki_onayli = str(PIYASA_ARA_DURUM.get("onayli_rejim", ""))
    rejim_degisti = onceki_onayli != rejim
    son_mesaj = float(PIYASA_ARA_DURUM.get("son_mesaj", 0) or 0)

    tr = time.gmtime(simdi + 3 * 60 * 60)
    tarih = time.strftime("%Y-%m-%d", tr)
    saat = int(tr.tm_hour)
    slot = f"{tarih}-{saat:02d}" if saat in PIYASA_DURUM_SAATLERI else ""
    kullanilan_slotlar = set(PIYASA_ARA_DURUM.get("gonderilen_slotlar", []))
    slot_mesaji = bool(slot and slot not in kullanilan_slotlar)
    degisim_mesaji = bool(rejim_degisti and (simdi - son_mesaj >= PIYASA_REJIM_DEGISIM_COOLDOWN or not onceki_onayli))

    PIYASA_ARA_DURUM["onayli_rejim"] = rejim
    PIYASA_ARA_DURUM["son_metrikler"] = m
    if not (slot_mesaji or degisim_mesaji):
        _piyasa_ara_kaydet()
        return

    telegram_gonder(_piyasa_ara_mesaj(m))
    PIYASA_ARA_DURUM["son_mesaj"] = simdi
    if slot_mesaji:
        kullanilan_slotlar.add(slot)
        PIYASA_ARA_DURUM["gonderilen_slotlar"] = sorted(kullanilan_slotlar)
    PIYASA_ARA_DURUM.setdefault("olcumler", []).append({
        "zaman": simdi,
        "rejim": rejim,
        "neden": "rejim_degisimi" if degisim_mesaji else "planli_durum",
        "metrikler": m,
        "giris_fiyatlari": {k: float(v) for k, v in fiyatlar.items() if k.endswith("TRY") and float(v or 0) > 0},
        "btc_giris": float(fiyatlar.get("BTCTRY", 0) or 0),
        "3s": None,
        "6s": None,
    })
    _piyasa_ara_kaydet()


def piyasa_ara_olcum_guncelle(fiyatlar, simdi=None):
    simdi = float(simdi or time.time())
    degisti = False
    for kayit in PIYASA_ARA_DURUM.get("olcumler", []):
        yas = simdi - float(kayit.get("zaman", 0) or 0)
        girisler = kayit.get("giris_fiyatlari") or {}
        getiriler = []
        for sym, ilk in girisler.items():
            son = float(fiyatlar.get(sym, 0) or 0)
            ilk = float(ilk or 0)
            if son > 0 and ilk > 0:
                getiriler.append((son / ilk - 1.0) * 100.0)
        piyasa_getiri = statistics.median(getiriler) if getiriler else None
        btc_ilk = float(kayit.get("btc_giris", 0) or 0)
        btc_son = float(fiyatlar.get("BTCTRY", 0) or 0)
        btc_getiri = (btc_son / btc_ilk - 1.0) * 100.0 if btc_ilk > 0 and btc_son > 0 else None
        for alan, ufuk in (("3s", 3 * 60 * 60), ("6s", 6 * 60 * 60)):
            if kayit.get(alan) is None and yas >= ufuk and piyasa_getiri is not None:
                kayit[alan] = {
                    "zaman": simdi,
                    "piyasa_medyan": round(piyasa_getiri, 3),
                    "btc": round(btc_getiri, 3) if btc_getiri is not None else None,
                }
                degisti = True
    if degisti:
        _piyasa_ara_kaydet()


def piyasa_ara_rapor_satirlari(pencere_bas, pencere_son):
    kayitlar = [
        x for x in PIYASA_ARA_DURUM.get("olcumler", [])
        if pencere_bas <= float(x.get("zaman", 0) or 0) < pencere_son
    ]
    sat = ["🌍 PİYASA ARA DURUMU DOĞRULUK TESTİ"]
    if not kayitlar:
        sat.append("• Bu rapor penceresinde gönderilmiş ara durum mesajı yok.")
        return "\n".join(sat)

    sat.append(f"• Gönderilen durum mesajı: {len(kayitlar)}")
    for alan, etiket in (("3s", "3 saat"), ("6s", "6 saat")):
        olculen = [x for x in kayitlar if isinstance(x.get(alan), dict)]
        if not olculen:
            sat.append(f"• {etiket}: henüz tamamlanan ölçüm yok")
            continue
        dogru = 0
        getiriler = []
        for x in olculen:
            getiri = float((x.get(alan) or {}).get("piyasa_medyan", 0) or 0)
            getiriler.append(getiri)
            zayif_uyari = str(x.get("rejim", "")) in {"Zayıf", "Çok Zayıf"}
            if (zayif_uyari and getiri <= 0) or (not zayif_uyari and getiri > 0):
                dogru += 1
        sat.append(
            f"• {etiket}: doğruluk %{dogru / len(olculen) * 100.0:.1f} "
            f"(n={len(olculen)}) | sonrası piyasa medyanı %{statistics.median(getiriler):+.2f}"
        )
    sat.append("• Ölçüm yalnız bilgilendirme mesajını değerlendirir; AL kapısını değiştirmez.")
    return "\n".join(sat)


def _s49_planli_rapor_zamani(simdi, meta):
    """08:00 Türkiye saatine sabitlenmiş 3 günlük rapor çevrimini yönetir.

    Dönüş: (gonderilsin_mi, planli_ts). İlk rapor 06.10.2026 08:00 TR,
    sonra her 72 saatte bir aynı saatte. Aynı çevrim ikinci kez gönderilmez.
    """
    if simdi < S49_ILK_3GUN_RAPOR_TS:
        return False, S49_ILK_3GUN_RAPOR_TS
    idx = int((simdi - S49_ILK_3GUN_RAPOR_TS) // YUZDE5_RAPOR_ARALIGI)
    planli = S49_ILK_3GUN_RAPOR_TS + idx * YUZDE5_RAPOR_ARALIGI
    son_planli = float(meta.get("son_planli_rapor_ts", 0) or 0)
    return son_planli < planli, planli



def _yuzde5_meta_yukle():
    try:
        if os.path.exists(_YUZDE5_META_DOSYA):
            with open(_YUZDE5_META_DOSYA, "r", encoding="utf-8") as f:
                d = json.load(f)
                return d if isinstance(d, dict) else {}
    except Exception as e:
        print("+%5 rapor meta okunamadı:", e)
    return {}


def _yuzde5_meta_kaydet(meta):
    try:
        klasor = os.path.dirname(os.path.abspath(_YUZDE5_META_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(_YUZDE5_META_DOSYA, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False)
    except Exception as e:
        print("+%5 rapor meta yazılamadı:", e)


def _sinyal_sira_yukle():
    try:
        if os.path.exists(SINYAL_SIRA_DOSYA):
            with open(SINYAL_SIRA_DOSYA, "r", encoding="utf-8") as f:
                veri = json.load(f)
                return veri if isinstance(veri, dict) else {}
    except Exception as e:
        print("Sinyal sıra dosyası okunamadı:", e)
    return {}


def _sinyal_sira_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(SINYAL_SIRA_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(SINYAL_SIRA_DOSYA, "w", encoding="utf-8") as f:
            json.dump(SINYAL_SIRA_GECMISI, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Sinyal sıra dosyası yazılamadı:", e)


def _sinyal_sira_hazirla(symbol):
    simdi = time.time()
    gecmis = SINYAL_SIRA_GECMISI.get(symbol, [])
    aktif = [
        x for x in gecmis
        if simdi - float(x.get("ts", 0) or 0) <= SINYAL_SIRA_PENCERE
    ]
    SINYAL_SIRA_GECMISI[symbol] = aktif
    return len(aktif) + 1, any(bool(x.get("hit5")) for x in aktif)


def _sinyal_sira_ekle(symbol, fiyat):
    simdi = time.time()
    aktif = [
        x for x in SINYAL_SIRA_GECMISI.get(symbol, [])
        if simdi - float(x.get("ts", 0) or 0) <= SINYAL_SIRA_PENCERE
    ]
    event_id = f"{symbol}-{int(simdi * 1000)}"
    aktif.append({"id": event_id, "ts": simdi, "fiyat": float(fiyat or 0), "hit5": False})
    SINYAL_SIRA_GECMISI[symbol] = aktif
    _sinyal_sira_kaydet()
    return event_id


def _sinyal_sira_hit5_isaretle(symbol, event_id=None):
    degisti = False
    for olay in reversed(SINYAL_SIRA_GECMISI.get(symbol, [])):
        if event_id is None or olay.get("id") == event_id:
            if not olay.get("hit5"):
                olay["hit5"] = True
                degisti = True
            break
    if degisti:
        _sinyal_sira_kaydet()


def _sira_etiketi(n):
    return f"{int(n)}️⃣"


SINYAL_SIRA_GECMISI = _sinyal_sira_yukle()


_YUZDE5_META = _yuzde5_meta_yukle()
if not _YUZDE5_META.get("baslangic"):
    _YUZDE5_META["baslangic"] = time.time()
    _YUZDE5_META["son_rapor"] = _YUZDE5_META["baslangic"]
    _yuzde5_meta_kaydet(_YUZDE5_META)


def _pct(yeni, eski):
    try:
        yeni = float(yeni)
        eski = float(eski)
        return ((yeni / eski) - 1.0) * 100 if eski else 0.0
    except Exception:
        return 0.0


def dakika_veri_getir(symbol, dakika=20):
    simdi = int(time.time())
    url = (
        f"https://graph-api.btcturk.com/v1/klines/history?"
        f"symbol={symbol}&resolution=1&from={simdi - (dakika * 60)}&to={simdi}"
    )
    r = requests.get(url, timeout=8)
    r.raise_for_status()
    return r.json()


def _pct_son(c, n):
    if len(c) <= n or not c[-1-n]:
        return 0.0
    return ((c[-1] - c[-1-n]) / c[-1-n]) * 100


def _v_yapisi_hesapla(kapanislar, hacimler=None, pencere=16):
    """Mum saymadan tepe-dip-toparlanma geometrisini ölçer."""
    bos = {
        "v_adayi": False, "v_dusus": 0.0, "v_toparlanma": 0.0,
        "v_geri_alim": 0.0, "v_dip_yasi": 0, "v_hacim_orani": 0.0,
    }
    try:
        c = [float(x) for x in list(kapanislar or [])[-pencere:] if float(x) > 0]
        if len(c) < 7:
            return bos
        v = [float(x or 0) for x in list(hacimler or [])[-len(c):]]
        n = len(c)
        en_iyi = None
        for dip_i in range(2, n - 1):
            dip_yasi = n - 1 - dip_i
            if dip_yasi < 1 or dip_yasi > V_MAX_DIP_YASI_DK:
                continue
            once = c[max(0, dip_i - 8):dip_i]
            if not once:
                continue
            tepe = max(once)
            dip = c[dip_i]
            guncel = c[-1]
            if tepe <= dip or dip <= 0:
                continue
            dusus = ((tepe - dip) / tepe) * 100
            toparlanma = ((guncel - dip) / dip) * 100
            geri_alim = ((guncel - dip) / (tepe - dip)) * 100
            if dusus < V_MIN_DUSUS or toparlanma < 0.80 or geri_alim < 45.0:
                continue
            hacim_orani = 0.0
            if len(v) == n:
                once_v = v[max(0, dip_i - 3):dip_i + 1]
                sonra_v = v[dip_i + 1:]
                once_ort = sum(once_v) / len(once_v) if once_v else 0.0
                sonra_ort = sum(sonra_v) / len(sonra_v) if sonra_v else 0.0
                hacim_orani = sonra_ort / once_ort if once_ort > 0 else 0.0
            puan = dusus + toparlanma + geri_alim / 10.0 - dip_yasi * 0.10
            if en_iyi is None or puan > en_iyi[0]:
                en_iyi = (puan, dusus, toparlanma, geri_alim, dip_yasi, hacim_orani)
        if en_iyi is None:
            return bos
        _, dusus, toparlanma, geri_alim, dip_yasi, hacim_orani = en_iyi
        return {
            "v_adayi": bool(
                dusus >= V_MIN_DUSUS
                and toparlanma >= 0.80
                and geri_alim >= 45.0
                and dip_yasi <= V_MAX_DIP_YASI_DK
            ),
            "v_dusus": round(dusus, 2),
            "v_toparlanma": round(toparlanma, 2),
            "v_geri_alim": round(geri_alim, 1),
            "v_dip_yasi": int(dip_yasi),
            "v_hacim_orani": round(hacim_orani, 2),
        }
    except Exception:
        return bos


def mikro_ivme_hesapla(symbol):
    """1-3-5-10 dk fiyat/hacim ivmesi. Ana motoru bozmaz, erken adayı destekler."""
    try:
        d = dakika_veri_getir(symbol, 20)
        c = d.get("c", [])
        l = d.get("l", [])
        v = d.get("v", [])
        if len(c) < 12 or len(v) < 12:
            return {}

        d1 = _pct_son(c, 1)
        d3 = _pct_son(c, 3)
        d5 = _pct_son(c, 5)
        d10 = _pct_son(c, 10)

        prev5 = sum(v[-6:-1]) / 5 if sum(v[-6:-1]) > 0 else 0
        hacim1x = (v[-1] / prev5) if prev5 > 0 else 0
        son3 = sum(v[-3:]) / 3
        once3 = sum(v[-6:-3]) / 3
        hacim_ivme = (son3 / once3) if once3 > 0 else 0

        basamak = False
        if len(c) >= 6:
            ks = c[-5:]
            ds = l[-5:] if len(l) >= 5 else ks
            yukselen_k = sum(1 for i in range(1, 5) if ks[i] >= ks[i-1]) >= 3
            yukselen_d = sum(1 for i in range(1, 5) if ds[i] >= ds[i-1]) >= 3
            basamak = yukselen_k and yukselen_d

        fiyat_ivme = d1 > 0 and d3 > 0 and (
            d1 >= (d3 / 3.0) * 1.15 or (d3 / 3.0) >= (d5 / 5.0) * 1.10
        )
        hacim_ivmeleniyor = hacim1x >= 1.35 or hacim_ivme >= 1.25
        sisti = d10 >= 6.5 or d5 >= 5.0 or d3 >= 4.0
        v_yapi = _v_yapisi_hesapla(c, v, 16)

        skor = 0
        if d1 >= 0.15: skor += 10
        if d1 >= 0.30: skor += 8
        if d3 >= 0.45: skor += 12
        if d3 >= 0.80: skor += 8
        if d5 >= 0.70: skor += 10
        if 0.8 <= d10 <= 5.5: skor += 8
        if hacim1x >= 1.35: skor += 12
        if hacim1x >= 1.80: skor += 8
        if hacim_ivme >= 1.25: skor += 10
        if fiyat_ivme: skor += 7
        if hacim_ivmeleniyor: skor += 7
        if basamak: skor += 10
        if sisti: skor -= 30

        return {
            "d1": round(d1, 3), "d3": round(d3, 3),
            "d5": round(d5, 3), "d10": round(d10, 3),
            "hacim1x": round(hacim1x, 2),
            "hacim_ivme": round(hacim_ivme, 2),
            "fiyat_ivme": fiyat_ivme,
            "hacim_ivmeleniyor": hacim_ivmeleniyor,
            "basamak": basamak,
            "sisti": sisti,
            "skor": max(0, min(100, skor)),
            **v_yapi,
        }
    except Exception as e:
        print(f"[MIKRO] {symbol}: {e}")
        return {}


def destek_skorlari(aday):
    """Giriş/Devam puanları bilgi amaçlıdır; tek başına AL'ı engellemez."""
    t = aday.get("teknik") or {}
    m = aday.get("mikro") or {}
    rsi = t.get("rsi")
    adx = t.get("adx")
    macd = t.get("macd_hist")
    ema20, ema50 = t.get("ema20"), t.get("ema50")
    fiyat = float(aday.get("fiyat", 0) or 0)

    ema_ok = ema20 is not None and ema50 is not None and ema20 > ema50 and fiyat > ema20
    macd_ok = macd is not None and macd > 0

    giris = 40
    if ema_ok: giris += 15
    if macd_ok: giris += 12
    if rsi is not None and 50 <= rsi <= 68: giris += 12
    elif rsi is not None and 68 < rsi <= 75: giris += 5
    elif rsi is not None and rsi > 78: giris -= 12
    if adx is not None and adx >= 30: giris += 10
    elif adx is not None and adx >= 25: giris += 6
    if m.get("basamak"): giris += 6
    if float(m.get("hacim_ivme", 0) or 0) >= 1.25: giris += 5

    devam = 35
    devam += min(20, max(0, float(aday.get("ai_skoru", 0) or 0) - 70) * 0.5)
    devam += min(15, max(0, float(aday.get("radar_skoru", 0) or 0) - 55) * 0.35)
    if adx is not None and adx >= 30: devam += 10
    if macd_ok: devam += 8
    if aday.get("btcden_guclu"): devam += 6
    if aday.get("momentum_hizlaniyor"): devam += 4
    if aday.get("hacim_hizlaniyor"): devam += 4

    return round(max(0, min(100, giris)), 1), round(max(0, min(100, devam)), 1)


def kalicilik_skoru_hesapla(aday):
    """Kalıcılık skoru yalnızca bilgi üretir; karar ve filtreleri değiştirmez."""
    symbol = aday.get("symbol", "")
    t = aday.get("teknik") or {}
    m = aday.get("mikro") or {}

    fiyat = float(aday.get("fiyat", 0) or 0)
    hacim = float(aday.get("hacim", 0) or 0)
    d1 = float(m.get("d1", 0) or 0)
    d3m = float(m.get("d3", 0) or 0)
    d5m = float(m.get("d5", 0) or 0)
    d10m = float(m.get("d10", 0) or 0)
    degisim3 = float(aday.get("degisim3", 0) or 0)
    btc_fark3 = float(aday.get("btc_fark3", 0) or 0)
    adx = t.get("adx")
    rsi = t.get("rsi")
    macd = t.get("macd_hist")
    ema20, ema50 = t.get("ema20"), t.get("ema50")

    ema_ok = ema20 is not None and ema50 is not None and fiyat > 0 and ema20 > ema50 and fiyat > ema20
    macd_ok = macd is not None and macd > 0

    skor = 35.0
    nedenler = []

    if ema_ok:
        skor += 8; nedenler.append("EMA trendi korunuyor")
    if macd_ok:
        skor += 7; nedenler.append("MACD pozitif")
    if adx is not None:
        if adx >= 40:
            skor += 14; nedenler.append("ADX çok güçlü")
        elif adx >= 30:
            skor += 10; nedenler.append("ADX güçlü")
        elif adx >= 25:
            skor += 5
        elif adx < 20:
            skor -= 8

    if hacim >= 8:
        skor += 10; nedenler.append("hacim çok güçlü")
    elif hacim >= 5:
        skor += 8; nedenler.append("hacim güçlü")
    elif hacim >= 2:
        skor += 4
    elif hacim < 0.8:
        skor -= 6

    if aday.get("hacim_hizlaniyor"):
        skor += 5; nedenler.append("hacim hızlanıyor")
    if aday.get("momentum_hizlaniyor"):
        skor += 4; nedenler.append("momentum hızlanıyor")
    if aday.get("btc_farki_aciliyor"):
        skor += 4; nedenler.append("BTC farkı açılıyor")
    if aday.get("lider_gucleniyor"):
        skor += 4; nedenler.append("liderlik güçleniyor")
    if aday.get("basamakli_trend"):
        skor += 6; nedenler.append("basamaklı yapı")

    if btc_fark3 >= 2:
        skor += 7; nedenler.append("BTC'den belirgin güçlü")
    elif btc_fark3 >= 0.5:
        skor += 4
    elif btc_fark3 < -1:
        skor -= 7

    if d3m > 0 and d5m > 0 and d10m > 0:
        skor += 5
    if 0.5 <= d10m <= 5.5:
        skor += 4
    if m.get("basamak"):
        skor += 4
    if m.get("sisti") or d10m >= 7 or d5m >= 5:
        skor -= 12; nedenler.append("kısa vadede şişme riski")
    if d1 < -0.8 and d3m < 0:
        skor -= 5

    if rsi is not None:
        if 52 <= rsi <= 70:
            skor += 5
        elif 70 < rsi <= 77:
            skor += 1
        elif rsi > 82:
            skor -= 10; nedenler.append("RSI aşırı sıcak")
        elif rsi < 45:
            skor -= 6

    hist = kalicilik_gecmisi.setdefault(symbol, [])
    if hist:
        sonlar = hist[-3:]
        hacim_koruma = sum(1 for x in sonlar if hacim >= x.get("hacim", hacim) * 0.80)
        trend_koruma = sum(1 for x in sonlar if degisim3 >= x.get("degisim3", degisim3) - 0.50)
        btc_koruma = sum(1 for x in sonlar if btc_fark3 >= x.get("btc_fark3", btc_fark3) - 0.40)
        n = len(sonlar)
        if n >= 2 and hacim_koruma >= n - 1:
            skor += 6; nedenler.append("hacim birkaç taramadır korunuyor")
        if n >= 2 and trend_koruma >= n - 1:
            skor += 7; nedenler.append("3s güç birkaç taramadır korunuyor")
        if n >= 2 and btc_koruma >= n - 1:
            skor += 4
        if n >= 2 and hacim_koruma == 0 and trend_koruma == 0:
            skor -= 8; nedenler.append("güç hızlı sönüyor")

    hist.append({"zaman": time.time(), "hacim": hacim, "degisim3": degisim3, "btc_fark3": btc_fark3, "d1": d1, "d3m": d3m})
    if len(hist) > KALICILIK_GECMIS_UZUNLUK:
        del hist[:-KALICILIK_GECMIS_UZUNLUK]

    skor = round(max(0, min(100, skor)), 1)
    if skor >= 80:
        etiket = "Uzun devam adayı"
    elif skor >= 68:
        etiket = "Devam güçlü"
    elif skor >= 55:
        etiket = "Orta / izle"
    else:
        etiket = "Hızlı hareket / dönüş riski"
    return skor, etiket, nedenler[:4]



def bes_plus_profil_yumusak(aday):
    """+%5 ve üstü hareketlerde gözlenen ortak yapıyı 0-100 puanlar.
    Bu puan ASLA tek başına AL vetosu değildir; iyi adayları sert eşiklerle kaybetmemek için bilgi/öncelik amaçlıdır.
    """
    mikro = aday.get("mikro") or {}
    teknik = aday.get("teknik") or {}
    d1 = float(mikro.get("d1", 0) or 0)
    d3 = float(mikro.get("d3", 0) or 0)
    d5 = float(mikro.get("d5", 0) or 0)
    d10 = float(mikro.get("d10", 0) or 0)
    hacim = float(aday.get("hacim", 0) or 0)
    radar = float(aday.get("radar_skoru", 0) or 0)
    devam = float(aday.get("devam_gucu", 0) or 0)
    kal = float(aday.get("kalicilik_skoru", 0) or 0)
    rel = int(aday.get("goreceli_guc_bonus", 0) or 0)
    adx = teknik.get("adx")

    skor = 0.0
    nedenler = []

    if rel >= 2:
        skor += 18; nedenler.append("60dk göreceli güç +2")
    elif rel == 1:
        skor += 8; nedenler.append("60dk göreceli güç +1")

    if d1 > 0 and d3 > 0 and d5 > 0 and d10 > 0:
        skor += 18; nedenler.append("1/3/5/10dk birlikte pozitif")
    elif d3 > 0 and d5 > 0 and d10 > 0:
        skor += 12; nedenler.append("3/5/10dk birlikte pozitif")
    elif d3 > 0 and d5 > 0:
        skor += 6; nedenler.append("3/5dk pozitif")

    # Hacim ve Radar ayrı ayrı destek verir; biri düşük diye kazananı sert veto etmeyiz.
    if hacim >= 7:
        skor += 14; nedenler.append("hacim çok güçlü")
    elif hacim >= 5:
        skor += 11; nedenler.append("hacim güçlü")
    elif hacim >= 3:
        skor += 8
    elif hacim >= 2:
        skor += 4

    if radar >= 90:
        skor += 12; nedenler.append("Radar çok güçlü")
    elif radar >= 80:
        skor += 9
    elif radar >= 70:
        skor += 6
    elif radar >= 60:
        skor += 3

    if devam >= 85:
        skor += 14; nedenler.append("Devam çok yüksek")
    elif devam >= 75:
        skor += 10; nedenler.append("Devam yüksek")
    elif devam >= 65:
        skor += 6

    if kal >= 95:
        skor += 10; nedenler.append("Kalıcılık çok yüksek")
    elif kal >= 85:
        skor += 7
    elif kal >= 75:
        skor += 4

    if aday.get("momentum_hizlaniyor"):
        skor += 5; nedenler.append("momentum hızlanıyor")
    if aday.get("btc_farki_aciliyor"):
        skor += 4; nedenler.append("BTC farkı açılıyor")
    if aday.get("basamakli_trend"):
        skor += 4; nedenler.append("basamaklı trend")
    if aday.get("hacim_hizlaniyor"):
        skor += 3; nedenler.append("hacim hızlanıyor")
    if adx is not None and float(adx) >= 30:
        skor += 3

    skor = round(max(0.0, min(100.0, skor)), 1)
    if skor >= 80:
        etiket = "🔥 5+ güçlü benzerlik"
    elif skor >= 65:
        etiket = "✅ 5+ uyumlu"
    elif skor >= 50:
        etiket = "🟡 5+ orta"
    else:
        etiket = "⚪ 5+ zayıf benzerlik"
    return skor, etiket, nedenler[:6]

def _rejim_etiketi(x, guclu=1.0, zayif=-1.0):
    try:
        x = float(x)
    except Exception:
        x = 0.0
    if x >= guclu:
        return "Güçlü"
    if x <= zayif:
        return "Zayıf"
    return "Yatay"



def _kesif_json_yukle(path, varsayilan):
    try:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                d = json.load(f)
                return d
    except Exception as e:
        print("3 günlük keşif dosyası okunamadı:", e)
    return varsayilan


def _kesif_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(KESIF_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        # 7 günden eski tamamlanmış keşif kayıtlarını buda; disk büyümesini sınırla.
        simdi = time.time()
        esik = simdi - 7 * 24 * 60 * 60
        temiz = [x for x in KESIF_KAYITLARI if (not x.get("tamamlandi")) or float(x.get("zaman", 0) or 0) >= esik]
        if len(temiz) > KESIF_MAX_KAYIT:
            temiz = temiz[-KESIF_MAX_KAYIT:]
        KESIF_KAYITLARI[:] = temiz
        with open(KESIF_DOSYA, "w", encoding="utf-8") as f:
            json.dump(KESIF_KAYITLARI, f, ensure_ascii=False)
    except Exception as e:
        print("3 günlük keşif dosyası yazılamadı:", e)


def _kesif_meta_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(KESIF_META_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(KESIF_META_DOSYA, "w", encoding="utf-8") as f:
            json.dump(KESIF_META, f, ensure_ascii=False)
    except Exception as e:
        print("3 günlük keşif meta yazılamadı:", e)


def kesif_gozlem_baslat(aday, btc_d, piyasa_medyan3):
    """AL şartı aramadan en güçlü teknik havuzdaki adayı gölge olarak izler."""
    _qrecord(aday.get("symbol"), aday.get("fiyat"), aday.get("mesaj_kapisi") or "teknik aday", "shadow", _qfeatures(aday))
    symbol = aday.get("symbol")
    giris = float(aday.get("fiyat", 0) or 0)
    if not symbol or giris <= 0:
        return
    simdi = time.time()
    erken_5dk_uygun = bool(
        aday.get("btc_mom_bekle_golge")
        and str(aday.get("h_ilk_karar", "")) != "🟢 AL"
        and str(aday.get("risk", "")) != "Yüksek"
    )
    # Aynı coin için çok sık kayıt açıp aynı hareketi yüzlerce kez sayma.
    # Farklı gölge bot etiketleri sonradan oluşursa mevcut harekete birleştir;
    # aynı fiyat hareketini üç ayrı başarı gibi sayma.
    for k in reversed(KESIF_KAYITLARI[-300:]):
        if k.get("symbol") == symbol and simdi - float(k.get("zaman", 0) or 0) < KESIF_ORNEKLEME_ARALIGI:
            eski_botlar = set(k.get("golge_botlar") or [])
            yeni_botlar = set(aday.get("golge_botlar") or [])
            birlesik = sorted(eski_botlar | yeni_botlar)
            golge_degisti = birlesik != sorted(eski_botlar)
            btc_mom_alanlari = (
                "btc_mom_bekle_golge", "btc_mom_bekle_d3", "btc_mom_bekle_d5",
                "btc_mom_bekle_blok", "btc_mom_bekle_radar",
            )
            btc_mom_degisti = any(
                bool(aday.get(alan)) and not bool(k.get(alan)) for alan in btc_mom_alanlari
            )
            erken_5dk_yeni = erken_5dk_uygun and not bool(k.get("erken_5dk_adayi"))
            if golge_degisti or btc_mom_degisti or erken_5dk_yeni:
                k["golge_botlar"] = birlesik
                k["golge_v11_al"] = bool(k.get("golge_v11_al") or aday.get("golge_v11_al"))
                k["golge_v12_al"] = bool(k.get("golge_v12_al") or aday.get("golge_v12_al"))
                k["golge_main13_al"] = bool(k.get("golge_main13_al") or aday.get("golge_main13_al"))
                k["golge_herhangi_al"] = bool(birlesik)
                for alan in btc_mom_alanlari:
                    k[alan] = bool(k.get(alan) or aday.get(alan))
                if erken_5dk_yeni:
                    k["erken_5dk_adayi"] = True
                    k["erken_5dk_zaman"] = simdi
                    k["erken_5dk_giris"] = giris
                _kesif_kaydet()
            return

    m = aday.get("mikro") or {}
    teknik = aday.get("teknik") or {}
    try:
        adx = float(teknik.get("adx", 0) or 0)
    except (TypeError, ValueError):
        adx = 0.0
    rec = {
        "symbol": symbol, "zaman": simdi, "giris": giris,
        "max_getiri": 0.0, "min_getiri": 0.0, "son_getiri": None, "tamamlandi": False,
        "hedef4_sure_sn": None, "hedef5_sure_sn": None, "hedef7_sure_sn": None, "hedef20_sure_sn": None,
        "geri_verme_puan": None, "geri_verme_orani": None,
        "karar": aday.get("karar", ""), "kategori": aday.get("radar_kategori", ""),
        "piyasa_rejim": _rejim_etiketi(piyasa_medyan3),
        "btc_rejim": _rejim_etiketi(float(btc_d.get("3s", 0) or 0)),
        "radar": float(aday.get("radar_skoru", 0) or 0),
        "genel": float(aday.get("genel_skor", 0) or 0),
        "kalite": float(aday.get("kalite_skoru", 0) or 0),
        "kod_kalite": float(aday.get("kod_oneri_kalite", 0) or 0),
        "kod_genel": float(aday.get("kod_oneri_genel_norm", 0) or 0),
        "kod_momentum": float(aday.get("kod_oneri_momentum_kalite", 0) or 0),
        "kod_momentum_blok": float(aday.get("kod_oneri_momentum_blok", 0) or 0),
        "kod_kalicilik_bant": float(aday.get("kod_oneri_kalicilik_bant", 0) or 0),
        "kod_genel_bonus": float(aday.get("kod_oneri_genel_bonus", 0) or 0),
        "kod_momentum_bonus": float(aday.get("kod_oneri_momentum_bonus", 0) or 0),
        "kod_lider_d3_bonus": float(aday.get("kod_oneri_lider_d3_bonus", 0) or 0),
        "kod_momentum_esik_uygun": bool(float(aday.get("kod_oneri_momentum_kalite", 0) or 0) >= KOD_ONERI_MOMENTUM_ESIK),
        "kod_genel_esik_guclu_uygun": bool(_rejim_etiketi(piyasa_medyan3) == "Güçlü" and float(aday.get("kod_oneri_genel_norm", 0) or 0) >= KOD_ONERI_GENEL_ESIK_GUCLU),
        "kod_kal_bant_guclu_uygun": bool(_rejim_etiketi(piyasa_medyan3) == "Güçlü" and float(aday.get("kod_oneri_kalicilik_bant", 0) or 0) >= KOD_ONERI_KALICILIK_BANT_ESIK),
        "ath_benzeri": bool(aday.get("ath_benzeri")),
        "ath_kapi_nedenleri": list(aday.get("ath_kapi_nedenleri", [])),
        "guclu_erken": bool(aday.get("guclu_erken")),
        "guclu_erken_nedenleri": list(aday.get("guclu_erken_nedenleri", [])),
        "goreceli_lider_mesaj": bool(aday.get("goreceli_lider_mesaj")),
        "goreceli_lider_nedenleri": list(aday.get("goreceli_lider_nedenleri", [])),
        "mikro_erken_mesaj": bool(aday.get("mikro_erken_mesaj")),
        "mikro_erken_nedenleri": list(aday.get("mikro_erken_nedenleri", [])),
        "v_donus_mesaj": bool(aday.get("v_donus_mesaj")),
        "v_donus_nedenleri": list(aday.get("v_donus_nedenleri", [])),
        "secili_al_mesaj": bool(aday.get("secili_al_mesaj")),
        "secili_al_nedenleri": list(aday.get("secili_al_nedenleri", [])),
        "s49_firsat_mesaj": bool(aday.get("s49_firsat_mesaj")),
        "s49_firsat_nedenleri": list(aday.get("s49_firsat_nedenleri", [])),
        "s49_ust_duzey_firsat": bool(aday.get("s49_ust_duzey_firsat")),
        "s49_ust_duzey_destek": int(aday.get("s49_ust_duzey_destek", 0) or 0),
        "s49_ust_duzey_toplam_destek": int(aday.get("s49_ust_duzey_toplam_destek", 0) or 0),
        "s49_ust_duzey_doygunluk": bool(aday.get("s49_ust_duzey_doygunluk")),
        "s49_guclu_devam": bool(aday.get("s49_guclu_devam")),
        "v_dusus": float(m.get("v_dusus", 0) or 0),
        "v_toparlanma": float(m.get("v_toparlanma", 0) or 0),
        "v_geri_alim": float(m.get("v_geri_alim", 0) or 0),
        "v_hacim_orani": float(m.get("v_hacim_orani", 0) or 0),
        "mesaj_kapisi": str(aday.get("mesaj_kapisi", "bekle")),
        "telegrama_gonderildi": False,
        "golge_v11_al": bool(aday.get("golge_v11_al")),
        "golge_v12_al": bool(aday.get("golge_v12_al")),
        "golge_main13_al": bool(aday.get("golge_main13_al")),
        "golge_herhangi_al": bool(aday.get("golge_herhangi_al")),
        "golge_botlar": list(aday.get("golge_botlar") or []),
        "golge_v12_neden": str(aday.get("golge_v12_neden", "")),
        "btc_mom_bekle_golge": bool(aday.get("btc_mom_bekle_golge")),
        "btc_mom_bekle_d3": bool(aday.get("btc_mom_bekle_d3")),
        "btc_mom_bekle_d5": bool(aday.get("btc_mom_bekle_d5")),
        "btc_mom_bekle_blok": bool(aday.get("btc_mom_bekle_blok")),
        "btc_mom_bekle_radar": bool(aday.get("btc_mom_bekle_radar")),
        "btc_mom_bekle_teknik_temiz": bool(aday.get("btc_mom_bekle_teknik_temiz")),
        "btc_mom_bekle_neden": str(aday.get("btc_mom_bekle_neden", "")),
        "erken_5dk_adayi": erken_5dk_uygun,
        "erken_5dk_zaman": simdi if erken_5dk_uygun else None,
        "erken_5dk_giris": giris if erken_5dk_uygun else None,
        "h_ilk_karar": str(aday.get("h_ilk_karar", "")),
        "kod_veto_nedeni": str(aday.get("kod_oneri_veto_nedeni", "")),
        "neden_ana_sayi": int(aday.get("neden_ana_sayi", 0) or 0),
        "risk": str(aday.get("risk", "")),
        "kod_surumu": "V56",
        "kesif_v": 15,
        "ai": float(aday.get("ai_skoru", 0) or 0),
        "devam": float(aday.get("devam_gucu", 0) or 0),
        "kalicilik": float(aday.get("kalicilik_skoru", 0) or 0),
        "hacim": float(aday.get("hacim", 0) or 0),
        "degisim1": float(aday.get("degisim1", 0) or 0),
        "degisim3": float(aday.get("degisim3", 0) or 0),
        "btc_fark3": float(aday.get("btc_fark3", 0) or 0),
        "btc_guc": float(aday.get("btc_guc_skoru", 0) or 0),
        "lider": float(aday.get("lider_skoru", 0) or 0),
        "rel": int(aday.get("goreceli_guc_bonus", 0) or 0),
        "coin_btc_60": float(aday.get("coin_btc_60", 0) or 0),
        "coin_piyasa_60": float(aday.get("coin_piyasa_60", 0) or 0),
        "rel60_birlesik_uygun": bool(aday.get("kod_oneri_rel60_uygun")),
        "rel60_birlesik_bonus": float(aday.get("kod_oneri_rel60_bonus", 0) or 0),
        "haftalik_golge_adx_ok": bool(aday.get("haftalik_golge_adx_ok")),
        "haftalik_golge_guc_ok": bool(aday.get("haftalik_golge_guc_ok")),
        "haftalik_golge_birlesik_ok": bool(aday.get("haftalik_golge_birlesik_ok")),
        "d1": float(m.get("d1", 0) or 0), "d3": float(m.get("d3", 0) or 0),
        "d5": float(m.get("d5", 0) or 0), "d10": float(m.get("d10", 0) or 0),
        "mikro_skor": float(m.get("skor", 0) or 0),
        "hacim_hiz": bool(aday.get("hacim_hizlaniyor")),
        "momentum_hiz": bool(aday.get("momentum_hizlaniyor")),
        "btc_fark_ac": bool(aday.get("btc_farki_aciliyor")),
        "lider_guc": bool(aday.get("lider_gucleniyor")),
        "basamak": bool(aday.get("basamakli_trend")),
        "trend_cok_guclu": adx >= 30.0,
    }
    KESIF_KAYITLARI.append(rec)
    _kesif_kaydet()


def gec_kalma_canli_kontrolu(aday):
    """İlk teknik gözlemden %2'den fazla uzaklaşmayı yalnız gölgede ölçer.

    Telegram AL mesajını engellemez. Adayın üç saatlik sonucu raporda,
    %2 kuralı uygulanmış olsaydı geçecek/elenecek diye karşılaştırılır.
    """
    symbol = str(aday.get("symbol", ""))
    fiyat = float(aday.get("fiyat", 0) or 0)
    simdi = time.time()
    if not symbol or fiyat <= 0:
        return True, 0.0, "ilk gözlem bulunamadı"

    kayit = None
    for k in reversed(KESIF_KAYITLARI[-300:]):
        if k.get("symbol") != symbol:
            continue
        if simdi - float(k.get("zaman", 0) or 0) > KESIF_ORNEKLEME_ARALIGI:
            break
        kayit = k
        break

    if kayit is None:
        return True, 0.0, "ilk gözlem bulunamadı"

    ilk_fiyat = float(kayit.get("giris", 0) or 0)
    if ilk_fiyat <= 0:
        return True, 0.0, "ilk fiyat geçersiz"

    getiri = round(_pct(fiyat, ilk_fiyat), 3)
    golge_kabul = getiri <= GEC_KALMA_CANLI_MAX_GETIRI
    aday["gec_kalma_ilk_fiyat"] = ilk_fiyat
    aday["gec_kalma_getiri"] = getiri
    aday["gec_kalma_canli_kabul"] = golge_kabul
    kayit["gec_kalma_canli_aday"] = True
    kayit["gec_kalma_canli_kabul"] = golge_kabul
    kayit["gec_kalma_canli_veto"] = not golge_kabul
    kayit["gec_kalma_canli_getiri"] = getiri
    kayit["gec_kalma_canli_fiyat"] = fiyat
    kayit["gec_kalma_canli_zamani"] = simdi
    _kesif_kaydet()

    neden = (
        f"ilk teknik gözlemden %{getiri:+.2f}; sınır %{GEC_KALMA_CANLI_MAX_GETIRI:.2f}"
    )
    # Gölge sonucu kaydedilir; canlı Telegram yolu her zaman açık kalır.
    return True, getiri, neden


def kesif_telegram_isaretle(aday):
    """En son gölge kaydını gerçek Telegram gönderimiyle event id üzerinden eşleştirir."""
    symbol = aday.get("symbol")
    if not symbol:
        return
    simdi = time.time()
    mesaj_fiyati = float(aday.get("fiyat", 0) or 0)
    event_id = aday.get("_sinyal_event_id")
    for k in reversed(KESIF_KAYITLARI[-300:]):
        if k.get("symbol") != symbol:
            continue
        if simdi - float(k.get("zaman", 0) or 0) > KESIF_ORNEKLEME_ARALIGI:
            break
        k["telegrama_gonderildi"] = True
        k["telegram_gonderim_zamani"] = simdi
        k["sinyal_event_id"] = event_id
        k["mesaj_kapisi"] = str(aday.get("mesaj_kapisi", k.get("mesaj_kapisi", "bekle")))
        ilk_zaman = float(k.get("zaman", simdi) or simdi)
        ilk_fiyat = float(k.get("giris", 0) or 0)
        k["telegram_gecikme_dk"] = round(max(0.0, (simdi - ilk_zaman) / 60.0), 2)
        if ilk_fiyat > 0 and mesaj_fiyati > 0:
            k["telegram_fiyati"] = mesaj_fiyati
            k["telegram_oncesi_getiri"] = round(_pct(mesaj_fiyati, ilk_fiyat), 3)
            k["telegram_oncesi_max_getiri"] = round(
                float(k.get("max_getiri", 0) or 0), 3
            )
            k["telegram_oncesi_min_getiri"] = round(
                float(k.get("min_getiri", 0) or 0), 3
            )
            k["telegram_oncesi_zirveden_geri"] = round(
                max(
                    0.0,
                    float(k.get("max_getiri", 0) or 0)
                    - float(k.get("telegram_oncesi_getiri", 0) or 0),
                ),
                3,
            )
        _kesif_kaydet()
        return


def kesif_gozlem_guncelle(ticker):
    if not KESIF_KAYITLARI:
        return
    simdi = time.time()
    fiyatlar = {}
    for c in ticker:
        try:
            sy = c.get("pair", "")
            f = float(c.get("last", 0) or 0)
            if sy and f > 0:
                fiyatlar[sy] = f
        except Exception:
            pass
    degisti = False
    for k in KESIF_KAYITLARI:
        if k.get("tamamlandi"):
            continue
        f = fiyatlar.get(k.get("symbol"))
        g = float(k.get("giris", 0) or 0)

        # V30: H=BEKLE + BTC/momentum erken adayını ilk uygun olduğu andan
        # beş dakika sonra yalnız fiyat korumasıyla ölç. Telegram/AL üretmez.
        if k.get("erken_5dk_adayi") and f:
            erken_zaman = float(k.get("erken_5dk_zaman", 0) or 0)
            erken_giris = float(k.get("erken_5dk_giris", 0) or 0)
            erken_gecen = simdi - erken_zaman if erken_zaman > 0 else 0
            erken_teyit = k.get("erken_5dk_teyit")
            if not isinstance(erken_teyit, dict) and erken_zaman > 0 and erken_giris > 0:
                if erken_gecen > ERKEN_5DK_BEKLEME + ERKEN_5DK_GECIKME_TOLERANSI:
                    k["erken_5dk_teyit"] = {
                        "uygun_olcum": False,
                        "neden": "5dk ölçüm penceresi kaçtı",
                        "olcum_gecikme_sn": int(erken_gecen - ERKEN_5DK_BEKLEME),
                    }
                    degisti = True
                elif erken_gecen >= ERKEN_5DK_BEKLEME:
                    erken_getiri = _pct(float(f), erken_giris)
                    k["erken_5dk_teyit"] = {
                        "uygun_olcum": True,
                        "zaman": simdi,
                        "fiyat": float(f),
                        "ilk_fiyata_getiri": round(erken_getiri, 3),
                        "fiyat_tabani": ERKEN_5DK_FIYAT_TABANI,
                        "fiyat_korundu": bool(erken_getiri >= ERKEN_5DK_FIYAT_TABANI),
                        "max_getiri": 0.0,
                        "min_getiri": 0.0,
                        "kalan_izleme_sn": max(
                            0,
                            int(
                                KESIF_IZLEME_SURESI
                                - (simdi - float(k.get("zaman", simdi) or simdi))
                            ),
                        ),
                    }
                    erken_teyit = k["erken_5dk_teyit"]
                    degisti = True

            erken_teyit = k.get("erken_5dk_teyit")
            if isinstance(erken_teyit, dict) and erken_teyit.get("uygun_olcum"):
                teyit_fiyati = float(erken_teyit.get("fiyat", 0) or 0)
                if teyit_fiyati > 0:
                    teyit_getiri = _pct(float(f), teyit_fiyati)
                    erken_teyit["max_getiri"] = round(
                        max(float(erken_teyit.get("max_getiri", 0) or 0), teyit_getiri), 3
                    )
                    erken_teyit["min_getiri"] = round(
                        min(float(erken_teyit.get("min_getiri", 0) or 0), teyit_getiri), 3
                    )
                    degisti = True

        if f and g > 0:
            r = _pct(f, g)
            k["max_getiri"] = round(max(float(k.get("max_getiri", 0) or 0), r), 3)
            k["min_getiri"] = round(min(float(k.get("min_getiri", 0) or 0), r), 3)
            gecen_sn = max(0, int(simdi - float(k.get("zaman", simdi))))
            for hedef in (4, 5, 7, 20):
                alan = f"hedef{hedef}_sure_sn"
                if r >= hedef and k.get(alan) is None:
                    k[alan] = gecen_sn
            degisti = True
        if simdi - float(k.get("zaman", simdi)) >= KESIF_IZLEME_SURESI:
            if f and g > 0:
                k["son_getiri"] = round(_pct(f, g), 3)
            tepe = float(k.get("max_getiri", 0) or 0)
            son = float(k.get("son_getiri", 0) or 0)
            geri_puan = max(0.0, tepe - son)
            k["geri_verme_puan"] = round(geri_puan, 3)
            k["geri_verme_orani"] = round(min(100.0, geri_puan / tepe * 100.0), 1) if tepe > 0 else 0.0
            k["tamamlandi"] = True
            k["tamamlanma_zamani"] = simdi
            degisti = True
    if degisti:
        _kesif_kaydet()


def _oran5(grup):
    if not grup:
        return 0.0
    return sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= 5.0) / len(grup) * 100.0


def _ortalama(grup, alan):
    vals = []
    for x in grup:
        try:
            vals.append(float(x.get(alan, 0) or 0))
        except Exception:
            pass
    return sum(vals) / len(vals) if vals else 0.0


def _medyan(grup, alan):
    vals = []
    for x in grup:
        try:
            vals.append(float(x.get(alan, 0) or 0))
        except Exception:
            pass
    return statistics.median(vals) if vals else 0.0


def _gercek_telegram_kayitlari(pencere_bas, pencere_son):
    """Gerçek AL mesajı fiyat/saatinden açılan kayıtları tekilleştirir."""
    secilen = []
    gorulen = set()
    for x in sorted(AL_OGRENME_KAYITLARI, key=lambda k: float(k.get("zaman", 0) or 0)):
        zaman = float(x.get("zaman", 0) or 0)
        if not (pencere_bas <= zaman < pencere_son) or not x.get("tamamlandi"):
            continue
        if str(x.get("kayit_tipi", "telegram")) != "telegram":
            continue
        event_id = x.get("sinyal_event_id")
        if event_id:
            anahtar = ("event", str(event_id))
        else:
            # Eski kayıtlarda event id yoksa aynı sembolün aynı dakikadaki
            # olası çift kaydını tek mesaj say.
            anahtar = ("eski", str(x.get("symbol", "")), int(zaman // 60))
        if anahtar in gorulen:
            continue
        gorulen.add(anahtar)
        secilen.append(x)
    return secilen


def _gec_kalma_rapor_satirlari(mesajlanan, mesajlanan_golge):
    """İlk gölge gözlem ile aynı event id'li gerçek AL sonucunu karşılaştırır."""
    gercek = {
        str(x.get("sinyal_event_id")): x
        for x in mesajlanan
        if x.get("sinyal_event_id")
    }
    eslesen = []
    for golge in mesajlanan_golge:
        event_id = golge.get("sinyal_event_id")
        if not event_id or str(event_id) not in gercek:
            continue
        if golge.get("telegram_oncesi_getiri") is None:
            continue
        eslesen.append((golge, gercek[str(event_id)]))

    sat = ["", "⏳ V32 GERÇEK MESAJ GECİKME / KOVALAMA ÖLÇÜMÜ"]
    if not eslesen:
        sat.append("• Yeni V32 mesajlarının event-id eşleşmesi ve 3 saatlik sonucu bekleniyor.")
        sat.append(f"• Gölge ölçüm aktif: >%{GEC_KALMA_CANLI_MAX_GETIRI:.0f} yükseliş bandı Telegram'ı engellemez.")
        return sat

    kazanan = [p for p in eslesen if float(p[1].get("max_getiri", 0) or 0) >= 5.0]
    yanlis = [
        p for p in eslesen
        if float(p[1].get("max_getiri", 0) or 0) < 5.0
        and float(p[1].get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
    ]

    def _cift_ort(grup, alan):
        if not grup:
            return 0.0
        return sum(float(g.get(alan, 0) or 0) for g, _ in grup) / len(grup)

    once_kazanan = sum(
        1 for g, _ in eslesen if float(g.get("telegram_oncesi_max_getiri", 0) or 0) >= 5.0
    )
    sat.append(
        f"• Event-id eşleşen gerçek mesaj: n={len(eslesen)} | Telegram'dan önce +%5 görmüş={once_kazanan}"
    )
    sat.append(
        f"• Kazanan gecikme {(_cift_ort(kazanan, 'telegram_gecikme_dk')):.1f}dk / "
        f"mesaj öncesi getiri %{_cift_ort(kazanan, 'telegram_oncesi_getiri'):+.2f} | "
        f"yanlış gecikme {(_cift_ort(yanlis, 'telegram_gecikme_dk')):.1f}dk / "
        f"mesaj öncesi getiri %{_cift_ort(yanlis, 'telegram_oncesi_getiri'):+.2f}"
    )

    for ust_sinir in GEC_KALMA_VETO_BANTLARI:
        kabul = [
            p for p in eslesen
            if float(p[0].get("telegram_oncesi_getiri", 0) or 0) <= ust_sinir
        ]
        kabul_kaz = sum(1 for _, a in kabul if float(a.get("max_getiri", 0) or 0) >= 5.0)
        kabul_yanlis = sum(
            1 for _, a in kabul
            if float(a.get("max_getiri", 0) or 0) < 5.0
            and float(a.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        )
        korunan = sum(
            1 for g, a in kazanan
            if float(g.get("telegram_oncesi_getiri", 0) or 0) <= ust_sinir
        )
        elenen = sum(
            1 for g, a in yanlis
            if float(g.get("telegram_oncesi_getiri", 0) or 0) > ust_sinir
        )
        sat.append(
            f"• İlk görülmeden yükseliş ≤%{ust_sinir:.0f}: kabul {len(kabul)}/{len(eslesen)} | "
            f"+%5 %{(kabul_kaz / len(kabul) * 100.0) if kabul else 0.0:.1f} | "
            f"yanlış %{(kabul_yanlis / len(kabul) * 100.0) if kabul else 0.0:.1f} | "
            f"kazanan koruma %{(korunan / len(kazanan) * 100.0) if kazanan else 0.0:.1f} | "
            f"yanlış eleme %{(elenen / len(yanlis) * 100.0) if yanlis else 0.0:.1f}"
        )
    sat.append(f"• V32 gölge kuralı: ≤%{GEC_KALMA_CANLI_MAX_GETIRI:.0f} ve üstü karşılaştırılır; Telegram AL engellenmez.")
    return sat


def _gec_kalma_canli_sonuc_satirlari(tamam):
    """V31 canlı %2 korumasının gölge sonuçlarını ayrı gösterir."""
    adaylar = [
        x for x in tamam
        if str(x.get("kod_surumu", "")) in {"V31", "V32", "V54", "V55", "V56"} and x.get("gec_kalma_canli_aday")
    ]
    kabul = [x for x in adaylar if x.get("gec_kalma_canli_kabul")]
    veto = [x for x in adaylar if x.get("gec_kalma_canli_veto")]

    def yanlis_oran(grup):
        if not grup:
            return 0.0
        return sum(
            1 for x in grup
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        ) / len(grup) * 100.0

    sat = ["", "🧪 V32 %2 GEÇ KALMA GÖLGE TESTİ"]
    if not adaylar:
        sat.append("• Henüz tamamlanan gölge ölçüm adayı yok.")
        return sat
    sat.append(
        f"• Toplam aday={len(adaylar)} | ≤%2={len(kabul)} | >%2={len(veto)}"
    )
    sat.append(
        f"• ≤%2 gölge grubu: +%5 %{_oran5(kabul):.1f} | yanlış %{yanlis_oran(kabul):.1f} | "
        f"ort. tepe %{_ortalama(kabul, 'max_getiri'):+.2f}"
    )
    sat.append(
        f"• >%2 gölge grubu: +%5 %{_oran5(veto):.1f} | yanlış %{yanlis_oran(veto):.1f} | "
        f"ort. tepe %{_ortalama(veto, 'max_getiri'):+.2f}"
    )
    sat.append("• İki grup da Telegram'a açıktır; kural yalnız karşılaştırma amacıyla ölçülür.")
    return sat


def _haftalik_guc_golge_rapor_satirlari(tamam):
    """Canlı Genel/Devam bonusunu ve gölge ADX ayrımını birlikte ölçer."""
    v31 = [
        x for x in tamam
        if str(x.get("kod_surumu", "")) in {"V31", "V32", "V54", "V55", "V56"}
        and "haftalik_golge_birlesik_ok" in x
        and str(x.get("mesaj_kapisi", "")) != "dusen_piyasa_firsati"
    ]
    adx_gecen = [x for x in v31 if x.get("haftalik_golge_adx_ok")]
    adx_diger = [x for x in v31 if not x.get("haftalik_golge_adx_ok")]
    guc_gecen = [x for x in v31 if x.get("haftalik_golge_guc_ok")]
    guc_diger = [x for x in v31 if not x.get("haftalik_golge_guc_ok")]
    birlesik = [x for x in v31 if x.get("haftalik_golge_birlesik_ok")]
    birlesik_diger = [x for x in v31 if not x.get("haftalik_golge_birlesik_ok")]

    sat = ["", "🧪 V32 GENEL/DEVAM +5 DESTEĞİ / ADX GÖLGE TESTİ"]
    if not v31:
        sat.append("• Yeni V32 gözlemleri tamamlandığında geçen/geçmeyen başarı karşılaştırılacak.")
        return sat
    sat.append(
        f"• ADX ≥{HAFTALIK_GOLGE_ADX_ESIK:.2f}: n={len(adx_gecen)} | +%5 %{_oran5(adx_gecen):.1f} | "
        f"altı n={len(adx_diger)} | +%5 %{_oran5(adx_diger):.1f}"
    )
    sat.append(
        f"• Genel ≥{HAFTALIK_GOLGE_GENEL_ESIK:.2f} veya Devam ≥{HAFTALIK_GOLGE_DEVAM_ESIK:.2f}: "
        f"n={len(guc_gecen)} | +%5 %{_oran5(guc_gecen):.1f} | diğer n={len(guc_diger)} | "
        f"+%5 %{_oran5(guc_diger):.1f}"
    )
    sat.append(
        f"• İkisi birlikte: n={len(birlesik)} | +%5 %{_oran5(birlesik):.1f} | "
        f"geçmeyen n={len(birlesik_diger)} | +%5 %{_oran5(birlesik_diger):.1f}"
    )
    sat.append(
        f"• Genel/Devam koşulu canlı kaliteye yalnız tek +{HAFTALIK_GUC_BONUS:.0f} destek verir; "
        "ADX puan üretmez ve gölgede ölçülür."
    )
    return sat


def _erken_5dk_rapor_satirlari(tamam):
    """H=BEKLE + BTC/momentum adaylarının erken 5dk fiyat korumasını ölçer."""
    adaylar = [
        x for x in tamam
        if str(x.get("kod_surumu", "")) in {"V31", "V32", "V54", "V55", "V56"} and x.get("erken_5dk_adayi")
    ]
    uygun = [
        x for x in adaylar
        if isinstance(x.get("erken_5dk_teyit"), dict)
        and x["erken_5dk_teyit"].get("uygun_olcum")
    ]
    sat = ["", "🌱 V32 H-BEKLE ERKEN 5DK FİYAT KORUMA [YALNIZ GÖLGE]"]
    if not uygun:
        sat.append(f"• Aday={len(adaylar)}; zamanında tamamlanan 5dk ölçümü henüz yok.")
        sat.append("• Telegram/AL üretmez; erken adayın geç mesajı beklemeden devam edip etmediğini ölçer.")
        return sat

    kabul = [x for x in uygun if x["erken_5dk_teyit"].get("fiyat_korundu")]
    gec_kaz = [x for x in kabul if float(x["erken_5dk_teyit"].get("max_getiri", 0) or 0) >= 5.0]
    gec_yanlis = [
        x for x in kabul
        if float(x["erken_5dk_teyit"].get("max_getiri", 0) or 0) < 5.0
        and float(x["erken_5dk_teyit"].get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
    ]
    ilk_kaz = [x for x in uygun if float(x.get("max_getiri", 0) or 0) >= 5.0]
    ilk_yanlis = [
        x for x in uygun
        if float(x.get("max_getiri", 0) or 0) < 5.0
        and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
    ]
    korunan = sum(1 for x in ilk_kaz if x["erken_5dk_teyit"].get("fiyat_korundu"))
    elenen = sum(1 for x in ilk_yanlis if not x["erken_5dk_teyit"].get("fiyat_korundu"))
    red_kazanan = sum(
        1 for x in ilk_kaz if not x["erken_5dk_teyit"].get("fiyat_korundu")
    )
    sat.append(
        f"• Aday={len(adaylar)} | zamanında ölçüm={len(uygun)} | fiyat koruyan={len(kabul)}"
    )
    sat.append(
        f"• Teyit sonrası +%5 %{(len(gec_kaz) / len(kabul) * 100.0) if kabul else 0.0:.1f} | "
        f"yanlış %{(len(gec_yanlis) / len(kabul) * 100.0) if kabul else 0.0:.1f} | "
        f"ilk kazananı koruma %{(korunan / len(ilk_kaz) * 100.0) if ilk_kaz else 0.0:.1f} | "
        f"ilk yanlışı eleme %{(elenen / len(ilk_yanlis) * 100.0) if ilk_yanlis else 0.0:.1f}"
    )
    sat.append(f"• Fiyat korumayı geçemeyip ilk gözlemden +%5 yapan={red_kazanan}")
    sat.append("• Sonuç yalnız gölgededir; canlı H kararını veya Telegram kapısını değiştirmez.")
    return sat


def _mesaj_basligi_performans_satirlari(mesajlanan):
    """Gerçek Telegram AL'larını başlıklarına göre kıyaslar; karar motorunu etkilemez."""
    basliklar = [
        ("guclu_erken", "🚨 Güçlü Erken"),
        ("mikro_erken", "🌱 Mikro Erken"),
        ("v_donus", "✅ V Dönüş"),
        ("secili_al", "🟢 Seçili AL"),
        ("s49_ust_duzey", "💎 S49 Üst Düzey Fırsat"),
        ("s49_firsat", "⚡ S49 Fırsat"),
        ("dusen_piyasa_firsati", "🔻 Düşen Piyasa Fırsatı"),
        ("v12_kurtarma", "🛟 V12 Teyitli Fırsat"),
        ("ath", "🔥 ATH Benzeri"),
    ]
    satirlar = ["", "🏆 MESAJ BAŞLIKLARI ZİRVE PERFORMANSI"]
    sonuclar = []

    for anahtar, etiket in basliklar:
        grup = [x for x in mesajlanan if str(x.get("mesaj_kapisi", "")) == anahtar]
        if not grup:
            satirlar.append(f"• {etiket}: veri yok")
            continue

        n = len(grup)
        tepeler = [float(x.get("max_getiri", 0) or 0) for x in grup]
        p3 = sum(1 for v in tepeler if v >= 3.0) / n * 100.0
        p5 = sum(1 for v in tepeler if v >= 5.0) / n * 100.0
        p10 = sum(1 for v in tepeler if v >= 10.0) / n * 100.0
        p20 = sum(1 for v in tepeler if v >= 20.0) / n * 100.0
        ort_tepe = sum(tepeler) / n
        medyan_tepe = statistics.median(tepeler)
        en_yuksek = max(tepeler)
        yanlis = sum(
            1 for x in grup
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        ) / n * 100.0
        hedef5_sureleri = [
            float(x.get("hedef5_sure_sn")) / 60.0
            for x in grup if x.get("hedef5_sure_sn") is not None
        ]
        sure_metni = (
            f" | +%5 medyan {statistics.median(hedef5_sureleri):.0f}dk"
            if hedef5_sureleri else ""
        )
        satirlar.append(
            f"• {etiket}: n={n} | +%3 %{p3:.1f} | +%5 %{p5:.1f} | +%10 %{p10:.1f} | +%20 %{p20:.1f} | "
            f"zirve ort. %{ort_tepe:+.2f} / medyan %{medyan_tepe:+.2f} / en yüksek %{en_yuksek:+.2f} | "
            f"yanlış %{yanlis:.1f}{sure_metni}"
        )
        sonuclar.append((n, medyan_tepe, ort_tepe, etiket))

    yeterli = [x for x in sonuclar if x[0] >= 5]
    if yeterli:
        n, medyan_tepe, ort_tepe, etiket = max(yeterli, key=lambda x: (x[1], x[2], x[0]))
        satirlar.append(
            f"• Düzenli zirve lideri: {etiket} | medyan %{medyan_tepe:+.2f} | "
            f"ortalama %{ort_tepe:+.2f} | n={n}"
        )
    else:
        satirlar.append("• Zirve lideri için her başlıkta en az 5 tamamlanmış mesaj bekleniyor.")

    satirlar.append("• Liderlik tek en yüksek coine göre değil; medyan, ortalama ve örnek sayısıyla belirlenir.")
    return satirlar


def _kisa_neden_performans_satirlari(mesajlanan):
    """Gerçek Telegram mesajlarında kısa hedefi taşıyan nedenleri/karışımları ayırır."""
    satirlar = ["", "🧬 KISA HEDEFTE EN ÇOK KAZANDIRAN NEDENLER"]
    if len(mesajlanan) < 8:
        satirlar.append(f"• Örnek yetersiz: n={len(mesajlanan)}; en az 8 tamamlanmış mesaj bekleniyor.")
        return satirlar

    def cift_momentum(x):
        return (
            float(x.get("d3", 0) or 0) >= KOD_ONERI_D3_ESIK
            and float(x.get("d5", 0) or 0) >= KOD_ONERI_D5_ESIK
        )

    def trend_cok_guclu(x):
        if "trend_cok_guclu" in x:
            return bool(x.get("trend_cok_guclu"))
        return float(x.get("adx", 0) or 0) >= 30.0

    def secili_al(x):
        return bool(x.get("secili_al_mesaj")) or str(x.get("mesaj_kapisi", "")) == "secili_al"

    def oran(grup, hedef):
        return sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= hedef) / len(grup) * 100.0 if grup else 0.0

    def ozet(grup):
        tepeler = [float(x.get("max_getiri", 0) or 0) for x in grup]
        yanlis = sum(
            1 for x in grup
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        ) / len(grup) * 100.0 if grup else 0.0
        sureler = [float(x["hedef5_sure_sn"]) / 60.0 for x in grup if x.get("hedef5_sure_sn") is not None]
        return {
            "p5": oran(grup, 5), "p7": oran(grup, 7), "p20": oran(grup, 20),
            "yanlis": yanlis,
            "medyan": statistics.median(tepeler) if tepeler else 0.0,
            "sure": statistics.median(sureler) if sureler else None,
        }

    baz = oran(mesajlanan, 5)
    nedenler = [
        ("Trend çok güçlü", trend_cok_guclu),
        ("Çift momentum", cift_momentum),
        ("Momentum hızlanıyor", lambda x: bool(x.get("momentum_hizlaniyor") or x.get("momentum_hiz"))),
        ("Lider güçleniyor", lambda x: bool(x.get("lider_gucleniyor") or x.get("lider_guc"))),
        ("Hacim hızlanıyor", lambda x: bool(x.get("hacim_hizlaniyor") or x.get("hacim_hiz"))),
        ("BTC farkı açılıyor", lambda x: bool(x.get("btc_farki_aciliyor") or x.get("btc_fark_ac"))),
    ]
    neden_sonuclari = []
    for etiket, kosul in nedenler:
        grup = [x for x in mesajlanan if kosul(x)]
        if len(grup) < 5:
            continue
        z = ozet(grup)
        neden_sonuclari.append((z["p5"] - baz, z["p5"], z["p7"], -z["yanlis"], len(grup), etiket, z))

    if neden_sonuclari:
        for lift, _, _, _, n, etiket, z in sorted(neden_sonuclari, reverse=True)[:5]:
            sure = f" | +%5 medyan {z['sure']:.0f}dk" if z["sure"] is not None else ""
            satirlar.append(
                f"• {etiket}: n={n} | +%5 %{z['p5']:.1f} ({lift:+.1f} puan) | "
                f"+%7 %{z['p7']:.1f} | +%20 %{z['p20']:.1f} | "
                f"medyan tepe %{z['medyan']:+.2f} | yanlış %{z['yanlis']:.1f}{sure}"
            )
    else:
        satirlar.append("• Tekli nedenlerde raporlamak için en az 5 örnek bulunamadı.")

    kombinasyonlar = [
        ("Seçili AL + çift momentum", lambda x: secili_al(x) and cift_momentum(x)),
        ("Seçili AL + trend çok güçlü", lambda x: secili_al(x) and trend_cok_guclu(x)),
        ("Seçili AL + trend + çift momentum", lambda x: secili_al(x) and trend_cok_guclu(x) and cift_momentum(x)),
        ("Seçili AL + çift momentum + lider", lambda x: secili_al(x) and cift_momentum(x) and bool(x.get("lider_gucleniyor") or x.get("lider_guc"))),
        ("Seçili AL + çift momentum + BTC farkı", lambda x: secili_al(x) and cift_momentum(x) and bool(x.get("btc_farki_aciliyor") or x.get("btc_fark_ac"))),
        ("Seçili AL + çift momentum + hacim", lambda x: secili_al(x) and cift_momentum(x) and bool(x.get("hacim_hizlaniyor") or x.get("hacim_hiz"))),
        ("Trend çok güçlü + çift momentum", lambda x: trend_cok_guclu(x) and cift_momentum(x)),
    ]
    komb_sonuclari = []
    for etiket, kosul in kombinasyonlar:
        grup = [x for x in mesajlanan if kosul(x)]
        if len(grup) < 5:
            continue
        z = ozet(grup)
        komb_sonuclari.append((z["p5"] - baz, z["p5"], z["p7"], -z["yanlis"], len(grup), etiket, z))

    satirlar += ["", "🧩 SEÇİLİ AL İÇİNDE KISA KOMBİNASYON TESTİ"]
    if komb_sonuclari:
        for lift, _, _, _, n, etiket, z in sorted(komb_sonuclari, reverse=True)[:5]:
            satirlar.append(
                f"• {etiket}: n={n} | +%5 %{z['p5']:.1f} ({lift:+.1f} puan) | "
                f"+%7 %{z['p7']:.1f} | medyan tepe %{z['medyan']:+.2f} | yanlış %{z['yanlis']:.1f}"
            )
        yeterli = [x for x in komb_sonuclari if x[4] >= 8]
        if yeterli:
            _, _, _, _, n, etiket, z = max(yeterli, key=lambda x: (x[1], x[2], x[0], x[3], x[4]))
            satirlar.append(
                f"• En açık kısa kombinasyon: {etiket} | n={n} | +%5 %{z['p5']:.1f} | yanlış %{z['yanlis']:.1f}"
            )
        else:
            satirlar.append("• Kombinasyon lideri için aynı kalıpta en az 8 mesaj bekleniyor.")
    else:
        satirlar.append("• Kombinasyonlarda raporlamak için en az 5 örnek bulunamadı.")
    satirlar.append("• Bu bölüm yalnız gerçek Telegram mesajlarını ölçer; AL eşiklerini otomatik değiştirmez.")
    return satirlar


def _tekli_kesifler(grup):
    """Verinin kendi medyanında bölerek yüksek/alt grubun +%5 farkını bulur."""
    alanlar = [
        ("3dk momentum", "d3"), ("5dk momentum", "d5"), ("10dk momentum", "d10"),
        ("Kod Öneri Kalitesi", "kod_kalite"), ("Kod Genel Güç", "kod_genel"),
        ("Genel Güç / Momentum bloğu", "kod_momentum"), ("S49 Momentum Bloğu", "kod_momentum_blok"),
        ("Kod Kalıcılık Bandı", "kod_kalicilik_bant"),
        ("Devam Gücü", "devam"), ("Kalıcılık", "kalicilik"), ("Genel Güç", "genel"),
        ("Radar", "radar"), ("AI", "ai"), ("Hacim", "hacim"), ("Lider skoru", "lider"),
        ("BTC farkı 3s", "btc_fark3"), ("Mikro skor", "mikro_skor"),
    ]
    out = []
    for ad, key in alanlar:
        esik = _medyan(grup, key)
        hi = [x for x in grup if float(x.get(key, 0) or 0) >= esik]
        lo = [x for x in grup if float(x.get(key, 0) or 0) < esik]
        if len(hi) < 8 or len(lo) < 8:
            continue
        oh, ol = _oran5(hi), _oran5(lo)
        out.append((abs(oh-ol), oh-ol, ad, key, esik, oh, ol, len(hi), len(lo)))
    return sorted(out, reverse=True)


def _kombinasyon_kesifleri(grup):
    """Önceden yazılmış tek bir kombinasyona bağlı kalmadan ikili etkileşim tarar."""
    if len(grup) < 30:
        return []
    specs = []
    for ad, key in [
        ("3dk mom", "d3"), ("5dk mom", "d5"), ("Kod Kalitesi", "kod_kalite"),
        ("Kod Genel Güç", "kod_genel"), ("Genel Güç / Momentum bloğu", "kod_momentum"),
        ("S49 Momentum Bloğu", "kod_momentum_blok"), ("Kod Kalıcılık Bandı", "kod_kalicilik_bant"),
        ("Devam", "devam"), ("Kalıcılık", "kalicilik"), ("Genel Güç", "genel"), ("Hacim", "hacim"),
        ("Lider", "lider"), ("BTC farkı", "btc_fark3")
    ]:
        specs.append((ad, key, _medyan(grup, key), "num"))
    for ad, key in [
        ("momentum hızlanıyor", "momentum_hiz"), ("hacim hızlanıyor", "hacim_hiz"),
        ("BTC farkı açılıyor", "btc_fark_ac"), ("lider güçleniyor", "lider_guc"),
        ("basamaklı trend", "basamak")
    ]:
        specs.append((ad, key, True, "bool"))
    baz = _oran5(grup)
    sonuc = []
    for i in range(len(specs)):
        for j in range(i+1, len(specs)):
            a, b = specs[i], specs[j]
            def ok(x, sp):
                ad, key, es, typ = sp
                if typ == "bool": return bool(x.get(key))
                return float(x.get(key, 0) or 0) >= float(es)
            sec = [x for x in grup if ok(x,a) and ok(x,b)]
            if len(sec) < 8 or len(sec) > len(grup)*0.80:
                continue
            oran = _oran5(sec)
            lift = oran - baz
            sonuc.append((lift, oran, len(sec), a, b, baz))
    return sorted(sonuc, reverse=True)


def _rejim_kesifleri(grup):
    out=[]
    for rej in ("Güçlü", "Yatay", "Zayıf"):
        g=[x for x in grup if x.get("piyasa_rejim")==rej]
        if len(g) >= 12:
            out.append((rej, len(g), _oran5(g), _ortalama(g,"max_getiri")))
    return out


def _benzersiz_kesif_hareketleri(kayitlar):
    """Aynı coinin 3 saat içindeki örtüşen kayıtlarını tek hareket sayar."""
    hareketler = []
    son = {}
    for k in sorted(kayitlar, key=lambda x: float(x.get("zaman", 0) or 0)):
        symbol = k.get("symbol")
        zaman = float(k.get("zaman", 0) or 0)
        onceki = son.get(symbol)
        if onceki is None or zaman - float(onceki.get("ilk_zaman", 0) or 0) >= KESIF_IZLEME_SURESI:
            h = dict(k)
            h["ilk_zaman"] = zaman
            hareketler.append(h)
            son[symbol] = h
            continue
        onceki["max_getiri"] = max(
            float(onceki.get("max_getiri", 0) or 0),
            float(k.get("max_getiri", 0) or 0),
        )
        onceki["min_getiri"] = min(
            float(onceki.get("min_getiri", 0) or 0),
            float(k.get("min_getiri", 0) or 0),
        )
        onceki["telegrama_gonderildi"] = bool(
            onceki.get("telegrama_gonderildi") or k.get("telegrama_gonderildi")
        )
    return hareketler


def _kacan_kazanan_nedenleri(kayitlar):
    sayim = {}
    for x in kayitlar:
        nedenler = []
        if x.get("h_ilk_karar") != "🟢 AL":
            nedenler.append("H motoru AL vermedi")
        if float(x.get("kod_kalite", 0) or 0) < KOD_ONERI_KALITE_MIN:
            nedenler.append("Kod Kalitesi 76 altında")
        if float(x.get("d3", 0) or 0) < KOD_ONERI_D3_ESIK and float(x.get("d5", 0) or 0) < KOD_ONERI_D5_ESIK:
            nedenler.append("3dk/5dk momentum teyidi yok")
        if int(x.get("neden_ana_sayi", 0) or 0) < SECILI_AL_MIN_ANA_NEDEN:
            nedenler.append("Önemli neden 3/5 altında")
        if str(x.get("risk", "")) == "Yüksek":
            nedenler.append("Risk yüksek")
        if not nedenler:
            nedenler.append("Mesaj kapısı / tekrar koruması")
        for neden in nedenler:
            sayim[neden] = sayim.get(neden, 0) + 1
    return sorted(sayim.items(), key=lambda x: (-x[1], x[0]))


def kesif_raporu_gerekirse_gonder():
    """Her 3 günde bir saat 08:00 TR'de keşif + kod önerisi gönderir."""
    global KESIF_META
    simdi = time.time()
    gonder, planli_ts = _s49_planli_rapor_zamani(simdi, KESIF_META)
    if not gonder:
        return
    bas = planli_ts - KESIF_RAPOR_ARALIGI
    tamam = [x for x in KESIF_KAYITLARI if x.get("tamamlandi") and int(x.get("kesif_v", 0) or 0) >= 9 and float(x.get("zaman",0) or 0) >= bas]
    if len(tamam) < 20:
        mesaj = f"🧠 S49 3 GÜNLÜK KEŞİF RAPORU\n\nYeterli örnek yok: n={len(tamam)}. En az 20 tamamlanmış güçlü-aday gözlemi bekleniyor."
        print(mesaj); telegram_gonder(mesaj)
        KESIF_META["son_rapor"] = planli_ts
        KESIF_META["son_planli_rapor_ts"] = planli_ts
        _kesif_meta_kaydet(); return

    basarili=[x for x in tamam if float(x.get("max_getiri",0) or 0) >= 5]
    hedef20=[x for x in tamam if float(x.get("max_getiri",0) or 0) >= 20]
    sonen=[x for x in tamam if 1.0 <= float(x.get("max_getiri",0) or 0) < 5.0 and ((x.get("son_getiri") is not None and float(x.get("son_getiri",0) or 0) <= 0.5) or float(x.get("max_getiri",0) or 0)-float(x.get("son_getiri",0) or 0) >= 2.0)]
    zayif=[x for x in tamam if float(x.get("max_getiri",0) or 0) < 1.0]

    # En çok güçlenen üst %20: +5 eşiğine bağlı kalmadan verinin doğal kazananlarını gözlemler.
    sirali=sorted(tamam, key=lambda x: float(x.get("max_getiri",0) or 0), reverse=True)
    topn=max(5, int(round(len(sirali)*0.20)))
    guclenen=sirali[:topn]
    diger=sirali[topn:]

    benzersiz = _benzersiz_kesif_hareketleri(tamam)
    benzersiz_5 = [x for x in benzersiz if float(x.get("max_getiri", 0) or 0) >= 5.0]
    telegram_takipli = [x for x in tamam if x.get("kod_surumu") in {"V18", "V19", "V20", "V21", "V22", "V23", "V24", "V25", "V26", "V27", "V28", "V29", "V30", "V31", "V32", "V54", "V55", "V56"}]
    telegram_takipli_5 = [x for x in telegram_takipli if float(x.get("max_getiri", 0) or 0) >= 5.0]
    mesajlanan_golge = [x for x in telegram_takipli if x.get("telegrama_gonderildi")]
    # Başlık/neden performansı gölge kaydın daha erken fiyatından değil,
    # gerçek Telegram AL mesajının fiyatı ve saatinden hesaplanır.
    mesajlanan = _gercek_telegram_kayitlari(bas, planli_ts)
    yakalanan_5 = [x for x in telegram_takipli_5 if x.get("telegrama_gonderildi")]
    kacan_5 = [x for x in telegram_takipli_5 if not x.get("telegrama_gonderildi")]
    surumler = {}
    for x in tamam:
        surum = str(x.get("kod_surumu", "Önceki/Belirsiz"))
        surumler[surum] = surumler.get(surum, 0) + 1

    sat=[
        "🧠 S49 3 GÜNLÜK KEŞİF + KOD ÖNERİSİ",
        "",
        f"Gözlenen güçlü teknik aday: {len(tamam)} | +%5: {len(basarili)} (%{_oran5(tamam):.1f})",
        f"Sönen (+%1-5 sonra geri veren): {len(sonen)} | Baştan zayıf (<+%1): {len(zayif)}",
        "",
        "🔎 EN ÇOK GÜÇLENEN COİNLERDEN SERBEST GÖZLEM",
        f"Üst %20 grubun ort. tepesi: %{_ortalama(guclenen,'max_getiri'):+.2f} | diğerleri: %{_ortalama(diger,'max_getiri'):+.2f}",
        f"Benzersiz coin-hareket: {len(benzersiz)} | +%5: {len(benzersiz_5)}",
        f"Sürüm dağılımı: " + " | ".join(f"{k} n={v}" for k, v in sorted(surumler.items())),
        "",
        "📨 TELEGRAM YAKALAMA / KAÇIRMA",
        f"• V18+ takipli gözlem: {len(telegram_takipli)} | +%5: {len(telegram_takipli_5)}",
        f"• Gerçek Telegram sinyali: {len(mesajlanan)} | +%5 %{_oran5(mesajlanan):.1f}",
        f"• Gölge kayıtla eşleşen mesaj: {len(mesajlanan_golge)}",
        f"• Telegram öncesi gölge +%5: {len(yakalanan_5)}/{len(telegram_takipli_5)} | "
        f"mesaj dışı gölge +%5: {len(kacan_5)}",
        (
            "• S49 rapor modunda: canlı Telegram kapalıdır; başarı için ayrı "
            "'V32 Rapor Modu' sonuç raporu esas alınır."
            if S49_RAPOR_MODU
            else "• Canlı başarı için yalnız 'Gerçek Telegram sinyali' satırı esas alınır."
        ),
    ]
    if kacan_5:
        for neden, adet in _kacan_kazanan_nedenleri(kacan_5)[:4]:
            sat.append(f"• Kaçanlarda {neden}: {adet}")

    sat.extend(_mesaj_basligi_performans_satirlari(mesajlanan))
    sat.extend(_kisa_neden_performans_satirlari(mesajlanan))
    sat.extend(_gec_kalma_rapor_satirlari(mesajlanan, mesajlanan_golge))
    sat.extend(_gec_kalma_canli_sonuc_satirlari(tamam))
    sat.extend(_haftalik_guc_golge_rapor_satirlari(tamam))
    sat.extend(_erken_5dk_rapor_satirlari(tamam))

    v31_kayitlari = [x for x in tamam if str(x.get("kod_surumu", "")) in {"V31", "V32", "V54", "V55", "V56"}]
    rel60_gecen = [x for x in v31_kayitlari if x.get("rel60_birlesik_uygun")]
    rel60_diger = [x for x in v31_kayitlari if not x.get("rel60_birlesik_uygun")]
    sat += ["", "⚖️ V32 60DK GÖRECELİ GÜÇ BONUSU"]
    if v31_kayitlari:
        sat.append(
            f"• Birleşik eşik geçen: n={len(rel60_gecen)} | +%5 %{_oran5(rel60_gecen):.1f} | "
            f"diğerleri n={len(rel60_diger)} | +%5 %{_oran5(rel60_diger):.1f}"
        )
        sat.append(
            f"• Eşik: Coin-BTC ≥{REL60_BTC_ESIK:.2f} ve Coin-Piyasa ≥{REL60_PIYASA_ESIK:.2f}; "
            f"ikisi birlikte tek +{REL60_BIRLESIK_BONUS:.0f} kalite bonusu."
        )
    else:
        sat.append("• Yeni V32 gözlemleri tamamlandığında bonuslu/bonussuz başarı karşılaştırılacak.")

    # V22: Eski botların aynı veri üzerindeki gölge AL'larını S49 mesajlarıyla
    # karşılaştır. Aynı coin/hareket tek kayıttır; birden fazla bot etiketi taşıyabilir.
    golge_birlesik = [x for x in tamam if x.get("golge_herhangi_al")]
    golge_birlesik_5 = [x for x in golge_birlesik if float(x.get("max_getiri", 0) or 0) >= 5.0]
    golge_kacan_5 = [x for x in golge_birlesik_5 if not x.get("telegrama_gonderildi")]
    sat += [
        "",
        "🕵️ V11 / V12 / MAIN13 GÖLGE KAZANAN TARAMASI",
        f"• Üç botun en az birinin AL diyeceği: n={len(golge_birlesik)} | "
        f"+%5 %{_oran5(golge_birlesik):.1f} | S49'un kaçırdığı +%5={len(golge_kacan_5)}",
    ]
    for bot_adi, bot_alani in (("V11", "golge_v11_al"), ("V12", "golge_v12_al"), ("MAIN13", "golge_main13_al")):
        bot_grubu = [x for x in tamam if x.get(bot_alani)]
        bot_5 = [x for x in bot_grubu if float(x.get("max_getiri", 0) or 0) >= 5.0]
        bot_kacan = [x for x in bot_5 if not x.get("telegrama_gonderildi")]
        rejimler = {str(x.get("piyasa_rejim", "")) for x in bot_grubu if x.get("piyasa_rejim")}
        sat.append(
            f"• {bot_adi}: n={len(bot_grubu)} | +%5 %{_oran5(bot_grubu):.1f} | "
            f"S49 Telegram-gölge eşleşmesi={len(bot_5)-len(bot_kacan)}/{len(bot_5)} | "
            f"mesaj dışı gölge={len(bot_kacan)}"
        )
        if len(bot_grubu) >= 40 and len(rejimler) >= 2:
            sat.append(f"  ↳ {bot_adi} yolu kod önerisi için örnek/rejim eşiğini geçti; kazanan profili ayrıntılı sınanabilir.")
        else:
            sat.append(
                f"  ↳ Otomatik eşik değişmez: en az 40 gözlem ve 2 rejim bekleniyor "
                f"(şimdi n={len(bot_grubu)}, rejim={len(rejimler)})."
            )
    if golge_kacan_5:
        for neden, adet in _kacan_kazanan_nedenleri(golge_kacan_5)[:4]:
            sat.append(f"• Üç bot gölgesinde olup S49 mesajı dışındaki kazananlarda {neden}: {adet}")
    sat.append("• Gölge motor yalnız öğrenir; S49 kodunu ve Telegram AL kapılarını otomatik değiştirmez.")

    sat += ["", "🧪 H-BEKLE + BTC AYRIŞMA/MOMENTUM GÖLGE TESTİ"]
    btc_mom_v22_v23 = [x for x in tamam if str(x.get("kod_surumu", "")) in {"V22", "V23", "V24", "V25", "V26", "V27", "V28", "V29", "V30", "V31", "V32", "V54", "V55", "V56"}]
    btc_mom_gruplar = [
        ("BTC≥3.08 + 3dk≥0.31", "btc_mom_bekle_d3"),
        ("BTC≥3.08 + 5dk≥0.32", "btc_mom_bekle_d5"),
        ("BTC≥3.08 + Momentum Bloğu≥50", "btc_mom_bekle_blok"),
        ("BTC≥3.08 + Radar≥54.90", "btc_mom_bekle_radar"),
    ]
    for etiket, alan in btc_mom_gruplar:
        grup = [x for x in btc_mom_v22_v23 if x.get(alan)]
        if len(grup) >= 8:
            sat.append(
                f"• {etiket}: n={len(grup)} | +%5 %{_oran5(grup):.1f} | "
                f"ort. tepe %{_ortalama(grup, 'max_getiri'):+.2f}"
            )
        else:
            sat.append(f"• {etiket}: örnek yetersiz (n={len(grup)}, en az 8)")
    btc_mom_tumu = [x for x in btc_mom_v22_v23 if x.get("btc_mom_bekle_golge")]
    if len(btc_mom_tumu) >= 40:
        sat.append(
            f"• Birleşik gölge havuzu: n={len(btc_mom_tumu)} | +%5 %{_oran5(btc_mom_tumu):.1f}."
        )
        if _oran5(btc_mom_tumu) >= 35.0:
            sat.append("• İkinci mesaj sınıfı için başarı eşiği geçti; manuel inceleme ve tekrar doğrulama önerilir.")
        else:
            sat.append("• Başarı %35 altında; Telegram AL yolu açılmamalı.")
    else:
        sat.append(f"• Birleşik gölge havuzu n={len(btc_mom_tumu)}; karar için en az 40 gözlem bekleniyor.")
    sat.append("• Bu test H'nin yalnız BEKLE kararlarını ölçer; SAT/PAS ve yüksek risk kesinlikle geçmez, Telegram üretmez.")
    prof_fields=[("3dk mom","d3"),("5dk mom","d5"),("Kod Kalitesi","kod_kalite"),("Kod Genel Güç","kod_genel"),("Genel Güç / Momentum bloğu","kod_momentum"),("S49 Momentum Bloğu","kod_momentum_blok"),("Devam","devam"),("Kalıcılık","kalicilik"),("Genel Güç","genel"),("Hacim","hacim"),("Lider","lider")]

    # Hedef süresi hem +%20 bölümünde hem kombinasyon testinde kullanılır.
    # İlk kullanımdan önce tanımlı olmalı; aksi halde yeterli +%20 örneğinde
    # rapor UnboundLocalError ile yarıda kalır.
    def _sure_dk(grup, hedef):
        alan = f"hedef{hedef}_sure_sn"
        vals = [float(x[alan]) / 60.0 for x in grup if x.get(alan) is not None]
        return statistics.median(vals) if vals else None

    # Özellikle diğer botların işaretleyip S49'ın mesajlamadığı kazananların
    # ortak özelliklerini, aynı gölge havuzunda +%5 yapamayanlarla kıyasla.
    golge_yapamayan = [x for x in golge_birlesik if float(x.get("max_getiri", 0) or 0) < 5.0]
    sat += ["", "🔬 DİĞER BOT KAZANANI / S49 KAÇIRDI PROFİLİ"]
    if len(golge_kacan_5) >= 5 and len(golge_yapamayan) >= 8:
        farklar = []
        for ad, key in prof_fields:
            kaz = _ortalama(golge_kacan_5, key)
            kay = _ortalama(golge_yapamayan, key)
            olcek = max(1.0, (abs(kaz) + abs(kay)) / 2.0)
            farklar.append((abs(kaz - kay) / olcek, ad, kaz, kay))
        for _, ad, kaz, kay in sorted(farklar, reverse=True)[:5]:
            sat.append(f"• {ad}: kaçan kazanan {kaz:.2f} | gölge başarısız {kay:.2f}")
        sat.append("• Bu farklar sonraki raporda da aynı yöndeyse S49 kapısı için kod önerisine dönüşür.")
    else:
        sat.append(
            f"• Örnek yetersiz: S49'un kaçırdığı gölge +%5 n={len(golge_kacan_5)}, "
            f"gölge başarısız n={len(golge_yapamayan)}; en az 5/8 bekleniyor."
        )

    # İki raporda da S49'un kaçırdığı diğer-bot kazananlarında yüksek kısa
    # momentum/Momentum Bloğu görüldü. Canlı kapı açmadan, sıkı profilleri
    # ayrı ayrı ölçerek gerçek başarılarını doğrula.
    kurtarma_taban = [
        x for x in golge_birlesik
        if not x.get("telegrama_gonderildi")
        and "BEKLE" in str(x.get("h_ilk_karar", ""))
        and "Yüksek" not in str(x.get("risk", ""))
    ]
    kurtarma_profilleri = [
        (
            "3dk≥0.80 + 5dk≥0.80 + Momentum Bloğu≥60",
            [x for x in kurtarma_taban
             if float(x.get("d3", 0) or 0) >= 0.80
             and float(x.get("d5", 0) or 0) >= 0.80
             and float(x.get("kod_momentum_blok", 0) or 0) >= 60.0],
        ),
        (
            "Yukarıdaki profil + basamaklı trend",
            [x for x in kurtarma_taban
             if float(x.get("d3", 0) or 0) >= 0.80
             and float(x.get("d5", 0) or 0) >= 0.80
             and float(x.get("kod_momentum_blok", 0) or 0) >= 60.0
             and bool(x.get("basamak"))],
        ),
        (
            "Yukarıdaki profil + Kod Kalitesi≥65",
            [x for x in kurtarma_taban
             if float(x.get("d3", 0) or 0) >= 0.80
             and float(x.get("d5", 0) or 0) >= 0.80
             and float(x.get("kod_momentum_blok", 0) or 0) >= 60.0
             and bool(x.get("basamak"))
             and float(x.get("kod_kalite", 0) or 0) >= 65.0],
        ),
    ]
    sat += ["", "🛟 KAÇAN KAZANAN KURTARMA PROFİLİ [YALNIZ GÖLGE]"]
    for etiket, grup in kurtarma_profilleri:
        if len(grup) >= 8:
            yanlis_oran = sum(
                1 for x in grup
                if float(x.get("max_getiri", 0) or 0) < 5.0
                and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
            ) / len(grup) * 100.0
            sat.append(
                f"• {etiket}: n={len(grup)} | +%5 %{_oran5(grup):.1f} | "
                f"yanlış %{yanlis_oran:.1f} | ort. tepe %{_ortalama(grup, 'max_getiri'):+.2f}"
            )
        else:
            sat.append(f"• {etiket}: örnek yetersiz (n={len(grup)}, en az 8)")
    sat.append("• SAT/PAS ve yüksek risk geçmez; bu test Telegram mesajı üretmez.")

    ath_gecen = [x for x in tamam if x.get("ath_benzeri")]
    ath_bekleyen = [x for x in tamam if not x.get("ath_benzeri")]
    ath_bekleyen_5 = sum(1 for x in ath_bekleyen if float(x.get("max_getiri", 0) or 0) >= 5.0)
    ath_bekleyen_20 = sum(1 for x in ath_bekleyen if float(x.get("max_getiri", 0) or 0) >= 20.0)
    sat += ["", "🎯 ATH BENZERİ MESAJ KAPISI TESTİ"]
    if len(ath_gecen) >= 8 and len(ath_bekleyen) >= 8:
        sat.append(
            f"• Kapıyı geçen: n={len(ath_gecen)} | +%5 %{_oran5(ath_gecen):.1f} | "
            f"ort. tepe %{_ortalama(ath_gecen, 'max_getiri'):+.2f}"
        )
        sat.append(
            f"• Arka planda bekleyen: n={len(ath_bekleyen)} | +%5 %{_oran5(ath_bekleyen):.1f} | "
            f"kaçan +%5={ath_bekleyen_5}, kaçan +%20={ath_bekleyen_20}"
        )
        if _oran5(ath_bekleyen) + 5.0 >= _oran5(ath_gecen):
            sat.append("• UYARI: Kapı yeterince ayırmıyor olabilir; iyi aday kaçırmamak için eşikleri yeniden incele.")
        else:
            sat.append("• Kapı şimdilik seçiciliği artırıyor; sonraki raporda tekrar doğrula.")
    else:
        sat.append(
            f"• Örnek yetersiz: geçen n={len(ath_gecen)}, bekleyen n={len(ath_bekleyen)}; "
            "iki grupta da en az 8 tamamlanmış gözlem bekleniyor."
        )
    sat.append("• Kod önerileri ancak tekrarlı sonuçta fayda gösterirse bu kapının eşikleri yeniden ayarlanır.")

    erken_gecen = [x for x in tamam if x.get("guclu_erken")]
    digerleri = [x for x in tamam if not x.get("guclu_erken")]
    sat += ["", "🚨 GÜÇLÜ ERKEN UYARI KAPISI TESTİ"]
    if len(erken_gecen) >= 8 and len(digerleri) >= 8:
        sat.append(
            f"• Güçlü Erken: n={len(erken_gecen)} | +%5 %{_oran5(erken_gecen):.1f} | "
            f"ort. tepe %{_ortalama(erken_gecen, 'max_getiri'):+.2f}"
        )
        sat.append(
            f"• Diğer teknik adaylar: n={len(digerleri)} | +%5 %{_oran5(digerleri):.1f} | "
            f"ort. tepe %{_ortalama(digerleri, 'max_getiri'):+.2f}"
        )
        if _oran5(erken_gecen) <= _oran5(digerleri):
            sat.append("• UYARI: Güçlü Erken yolu ayırıcı görünmüyor; eşikleri gevşetme, yeniden incele.")
        else:
            sat.append("• Güçlü Erken yolu faydalı görünüyor; sonraki raporda tekrar doğrula.")
    else:
        sat.append(
            f"• Örnek yetersiz: güçlü erken n={len(erken_gecen)}, diğer n={len(digerleri)}; "
            "iki grupta da en az 8 tamamlanmış gözlem bekleniyor."
        )
    sat.append("• Eşikler tek bir kazanana göre değil, tekrarlanan +%5/+%20 sonuçlarına göre önerilir.")

    rel_lider = [x for x in tamam if x.get("goreceli_lider_mesaj")]
    rel_diger = [x for x in tamam if not x.get("goreceli_lider_mesaj")]
    sat += ["", "🎯 V11 TİPİ GÖRECELİ LİDER GÖLGE TESTİ"]
    if len(rel_lider) >= 8 and len(rel_diger) >= 8:
        sat.append(
            f"• Göreceli Lider: n={len(rel_lider)} | +%5 %{_oran5(rel_lider):.1f} | "
            f"ort. tepe %{_ortalama(rel_lider, 'max_getiri'):+.2f}"
        )
        sat.append(
            f"• Diğer teknik adaylar: n={len(rel_diger)} | +%5 %{_oran5(rel_diger):.1f} | "
            f"ort. tepe %{_ortalama(rel_diger, 'max_getiri'):+.2f}"
        )
        if _oran5(rel_lider) <= _oran5(rel_diger):
            sat.append("• UYARI: Göreceli Lider yolu ayırıcı görünmüyor; eşiği genişletmeden yeniden incele.")
        else:
            sat.append("• Göreceli Lider yolu faydalı görünüyor; sonraki raporda tekrar doğrula.")
    else:
        sat.append(
            f"• Örnek yetersiz: göreceli lider n={len(rel_lider)}, diğer n={len(rel_diger)}; "
            "iki grupta da en az 8 tamamlanmış gözlem bekleniyor."
        )
    sat.append("• RLC Telegram üretmez; aynı V11 profilinin tekrarlı sonuçları aranır.")

    mikro_gecen = [x for x in tamam if x.get("mikro_erken_mesaj")]
    mikro_diger = [x for x in tamam if not x.get("mikro_erken_mesaj")]
    sat += ["", "🌱 MİKRO ERKEN UYARI KAPISI TESTİ"]
    if len(mikro_gecen) >= 8 and len(mikro_diger) >= 8:
        sat.append(
            f"• Mikro Erken: n={len(mikro_gecen)} | +%5 %{_oran5(mikro_gecen):.1f} | "
            f"ort. tepe %{_ortalama(mikro_gecen, 'max_getiri'):+.2f}"
        )
        sat.append(
            f"• Diğer teknik adaylar: n={len(mikro_diger)} | +%5 %{_oran5(mikro_diger):.1f} | "
            f"ort. tepe %{_ortalama(mikro_diger, 'max_getiri'):+.2f}"
        )
        if _oran5(mikro_gecen) <= _oran5(mikro_diger):
            sat.append("• UYARI: Mikro Erken yolu ayırıcı görünmüyor; eşikleri yeniden incele.")
        else:
            sat.append("• Mikro Erken yolu faydalı görünüyor; sonraki raporda tekrar doğrula.")
    else:
        sat.append(
            f"• Örnek yetersiz: mikro erken n={len(mikro_gecen)}, diğer n={len(mikro_diger)}; "
            "iki grupta da en az 8 tamamlanmış gözlem bekleniyor."
        )
    sat.append("• Mikro eşikler tek BAT örneğiyle otomatik değiştirilmez; tekrarlı sonuç aranır.")

    v_gecen = [x for x in tamam if x.get("v_donus_mesaj")]
    v_diger = [x for x in tamam if not x.get("v_donus_mesaj")]
    sat += ["", "✅ V DÖNÜŞ TEYİDİ TESTİ"]
    if len(v_gecen) >= 8 and len(v_diger) >= 8:
        sat.append(
            f"• V Dönüş: n={len(v_gecen)} | +%5 %{_oran5(v_gecen):.1f} | "
            f"ort. tepe %{_ortalama(v_gecen, 'max_getiri'):+.2f}"
        )
        sat.append(
            f"• Diğer teknik adaylar: n={len(v_diger)} | +%5 %{_oran5(v_diger):.1f} | "
            f"ort. tepe %{_ortalama(v_diger, 'max_getiri'):+.2f}"
        )
        if _oran5(v_gecen) <= _oran5(v_diger):
            sat.append("• UYARI: V dönüş teyidi ayırıcı görünmüyor; eşikleri yeniden incele.")
        else:
            sat.append("• V dönüş teyidi faydalı görünüyor; sonraki raporda tekrar doğrula.")
    else:
        sat.append(
            f"• Örnek yetersiz: V dönüş n={len(v_gecen)}, diğer n={len(v_diger)}; "
            "iki grupta da en az 8 tamamlanmış gözlem bekleniyor."
        )
    sat.append("• V eşikleri mum sayısına göre değil, tekrarlanan dönüş başarısına göre önerilir.")

    # V31: Bu bölüm artık gölge başlangıç fiyatını değil, gerçek Telegram
    # fiyatı/saatinden açılmış event-id kaydını kullanır.
    secili_gecen = [
        x for x in mesajlanan
        if bool(x.get("secili_al_mesaj")) or str(x.get("mesaj_kapisi", "")) == "secili_al"
    ]
    secili_diger = [x for x in mesajlanan if x not in secili_gecen]
    sat += ["", "🟢 GERÇEK TELEGRAM SEÇİLİ AL DENGE TESTİ"]
    if len(secili_gecen) >= 8:
        sat.append(
            f"• Seçili AL: n={len(secili_gecen)} | +%5 %{_oran5(secili_gecen):.1f} | "
            f"ort. tepe %{_ortalama(secili_gecen, 'max_getiri'):+.2f}"
        )
        if secili_diger:
            sat.append(
                f"• Diğer gerçek başlıklar: n={len(secili_diger)} | +%5 %{_oran5(secili_diger):.1f} | "
                f"ort. tepe %{_ortalama(secili_diger, 'max_getiri'):+.2f}"
            )
    else:
        sat.append(
            f"• Örnek yetersiz: gerçek Seçili AL n={len(secili_gecen)}; en az 8 tamamlanmış mesaj bekleniyor."
        )
    sat.append("• Bu bölüm yalnız gerçek Telegram giriş fiyatı ve event-id sonucunu kullanır.")

    diffs=[]
    for ad,key in prof_fields:
        a,b=_ortalama(guclenen,key),_ortalama(diger,key)
        diffs.append((abs(a-b), ad, a, b))
    for _,ad,a,b in sorted(diffs, reverse=True)[:4]:
        sat.append(f"• {ad}: en güçlü %20 {a:.2f} | diğerleri {b:.2f}")

    sat += ["", "🚀 +%20 VE ÜZERİNE GİDENLER"]
    if len(hedef20) >= 5:
        sat.append(f"+%20 gören: {len(hedef20)}/{len(tamam)} (%{len(hedef20) / len(tamam) * 100:.1f})")
        diger20=[x for x in tamam if float(x.get("max_getiri",0) or 0) < 20]
        for ad,key in prof_fields:
            if len(diger20) < 5:
                break
            a,b=_ortalama(hedef20,key),_ortalama(diger20,key)
            sat.append(f"• {ad}: +%20 grubu {a:.2f} | diğerleri {b:.2f}")
        sat.append(f"• Medyan +%20 hedef süresi: {_sure_dk(hedef20, 20):.0f} dk" if _sure_dk(hedef20, 20) is not None else "• +%20 hedef süresi: hesaplanamadı")
    else:
        sat.append(f"Yeterli örnek yok: n={len(hedef20)}; özellikleri güvenilir biçimde ayırmak için en az 5 gözlem bekleniyor.")

    tek=_tekli_kesifler(tamam)
    sat += ["", "🧪 RAPOR EŞİKLERİNİN S49 SONUÇ TESTİ"]
    def _esik_karsilastir(etiket, sec, diger):
        if len(sec) < 5 or len(diger) < 5:
            sat.append(f"• {etiket}: örnek yetersiz (üst={len(sec)}, alt={len(diger)}; her grupta en az 5 gerekir)")
            return
        sat.append(
            f"• {etiket}: +%5 %{_oran5(sec):.1f} (n={len(sec)}) / alt %{_oran5(diger):.1f} (n={len(diger)})"
        )
    _esik_karsilastir("3dk momentum ≥0.31 [tüm rejimler]", [x for x in tamam if float(x.get("d3",0) or 0) >= 0.31], [x for x in tamam if float(x.get("d3",0) or 0) < 0.31])
    _esik_karsilastir("5dk momentum ≥0.32 [V22 bonus eşiği]", [x for x in tamam if float(x.get("d5",0) or 0) >= 0.32], [x for x in tamam if float(x.get("d5",0) or 0) < 0.32])
    _esik_karsilastir("5dk momentum ≥0.50 [eski referans]", [x for x in tamam if float(x.get("d5",0) or 0) >= 0.50], [x for x in tamam if float(x.get("d5",0) or 0) < 0.50])
    _esik_karsilastir("Genel Güç/Momentum Bloğu ≥55.87 [tüm rejimler]", [x for x in tamam if x.get("kod_momentum_esik_uygun")], [x for x in tamam if not x.get("kod_momentum_esik_uygun")])
    _esik_karsilastir(
        f"Kod Genel Güç ≥{KOD_ONERI_GENEL_ESIK_TUM:.2f} [tüm rejimler, +5 destek]",
        [x for x in tamam if float(x.get("kod_genel", 0) or 0) >= KOD_ONERI_GENEL_ESIK_TUM],
        [x for x in tamam if float(x.get("kod_genel", 0) or 0) < KOD_ONERI_GENEL_ESIK_TUM],
    )
    _guclu_tamam = [x for x in tamam if x.get("piyasa_rejim") == "Güçlü"]
    _esik_karsilastir("Genel Güç ≥65.50 [yalnız güçlü rejim]", [x for x in _guclu_tamam if x.get("kod_genel_esik_guclu_uygun")], [x for x in _guclu_tamam if not x.get("kod_genel_esik_guclu_uygun")])
    _esik_karsilastir("Kalıcılık bandı =100 [yalnız güçlü rejim]", [x for x in _guclu_tamam if x.get("kod_kal_bant_guclu_uygun")], [x for x in _guclu_tamam if not x.get("kod_kal_bant_guclu_uygun")])

    def _bant_satiri(etiket, grup):
        if not grup:
            return f"• {etiket}: n=0"
        uyari = " | örnek yetersiz" if len(grup) < 8 else ""
        return f"• {etiket}: +%5 %{_oran5(grup):.1f} (n={len(grup)}){uyari}"

    sat += ["", "🧠 KOD KALİTESİ BANT TESTİ [V18+]"]
    bant_taban = telegram_takipli if telegram_takipli else tamam
    kalite_bantlari = [
        ("<60", [x for x in bant_taban if float(x.get("kod_kalite", 0) or 0) < 60]),
        ("60–64.99", [x for x in bant_taban if 60 <= float(x.get("kod_kalite", 0) or 0) < 65]),
        ("65–69.99", [x for x in bant_taban if 65 <= float(x.get("kod_kalite", 0) or 0) < 70]),
        ("70–75.99", [x for x in bant_taban if 70 <= float(x.get("kod_kalite", 0) or 0) < 76]),
        ("≥76", [x for x in bant_taban if float(x.get("kod_kalite", 0) or 0) >= 76]),
    ]
    sat.extend(_bant_satiri(ad, grup) for ad, grup in kalite_bantlari)
    sat.append("• 76 eşiği ancak alt bantlardan tekrarlı biçimde daha başarılıysa korunur.")

    sat += ["", "📊 HACİM BANT TESTİ [V18+]"]
    hacim_bantlari = [
        ("<1.15x", [x for x in bant_taban if float(x.get("hacim", 0) or 0) < 1.15]),
        ("1.15–2.43x", [x for x in bant_taban if 1.15 <= float(x.get("hacim", 0) or 0) < 2.44]),
        ("2.44–4.99x", [x for x in bant_taban if 2.44 <= float(x.get("hacim", 0) or 0) < 5.0]),
        ("≥5.00x", [x for x in bant_taban if float(x.get("hacim", 0) or 0) >= 5.0]),
    ]
    sat.extend(_bant_satiri(ad, grup) for ad, grup in hacim_bantlari)
    sat.append("• Mutlak hacim sert kapı değildir; hacim hızlanması kalite katkısıdır.")

    sat += ["", "🧪 VERİNİN KENDİ BULDUĞU TEKLİ EŞİKLER"]
    for _,yon,ad,key,es,oh,ol,nh,nl in tek[:5]:
        if yon >= 0:
            sat.append(f"• {ad} ≥ {es:.2f}: +%5 %{oh:.1f} | altı %{ol:.1f} (n={nh}/{nl}) → BONUS/GÜÇLENDİR adayı")
        else:
            sat.append(f"• {ad} ≥ {es:.2f}: +%5 %{oh:.1f} | altı %{ol:.1f} (n={nh}/{nl}) → yüksek değer ters etki; CEZA/BANT araştır")

    komb=_kombinasyon_kesifleri(tamam)
    sat += ["", "🧩 OTOMATİK BULUNAN İKİLİ İLİŞKİLER"]
    if komb:
        for lift,oran,n,a,b,baz in komb[:4]:
            if lift < 5: break
            sat.append(f"• {a[0]} + {b[0]} → +%5 %{oran:.1f} (n={n}), bazdan {lift:+.1f} puan")
    else:
        sat.append("• Yeterince güçlü ikili ilişki yok.")

    # LRC'de görülen ani genişleme örüntüsünü, Rel+2'yi ayırıcı saymadan test et.
    def _hedef_orani(grup, hedef):
        return sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= hedef) / len(grup) * 100.0 if grup else 0.0

    def _combo_satiri(etiket, grup):
        sureler = []
        for hedef in (4, 5, 7, 20):
            dk = _sure_dk(grup, hedef)
            sureler.append(f"+%{hedef} {dk:.0f}dk" if dk is not None else f"+%{hedef} —")
        geri = _ortalama(grup, "geri_verme_orani")
        return (
            f"• {etiket}: n={len(grup)} | +%4 %{_hedef_orani(grup, 4):.1f} | "
            f"+%5 %{_hedef_orani(grup, 5):.1f} | +%7 %{_hedef_orani(grup, 7):.1f} | "
            f"+%20 %{_hedef_orani(grup, 20):.1f} | "
            f"süre {' / '.join(sureler)} | ort. geri verme %{geri:.1f}"
        )

    trend_mom_hacim = [x for x in tamam if x.get("trend_cok_guclu") and x.get("momentum_hiz") and x.get("hacim_hiz")]
    trend_mom_hacim_btc = [x for x in trend_mom_hacim if x.get("btc_fark_ac")]
    trend_mom_hacim_lider = [x for x in trend_mom_hacim if x.get("lider_guc")]
    trend_mom_hacim_btc_lider = [x for x in trend_mom_hacim if x.get("btc_fark_ac") and x.get("lider_guc")]
    kal_esik = _medyan(tamam, "kalicilik")
    trend_mom_hacim_kal = [x for x in trend_mom_hacim if float(x.get("kalicilik", 0) or 0) >= kal_esik]
    rel2_taban = [x for x in tamam if int(x.get("rel", 0) or 0) >= 2]

    sat += ["", "🧪 GÜÇLÜ TREND + MOMENTUM + HACİM BİRLİKTE TESTİ"]
    sat.append("Rel +2 ortak taban olarak raporlanır; ayırıcı kombinasyona dahil edilmez.")
    for etiket, grup in [
        ("Trend güçlü + momentum hızlanıyor + hacim hızlanıyor", trend_mom_hacim),
        ("Yukarıdaki üçlü + BTC farkı açılıyor", trend_mom_hacim_btc),
        ("Yukarıdaki üçlü + lider güçleniyor", trend_mom_hacim_lider),
        ("Üçlü + BTC farkı + lider güçleniyor", trend_mom_hacim_btc_lider),
        (f"Üçlü + Kalıcılık medyan üstü (≥{kal_esik:.1f})", trend_mom_hacim_kal),
    ]:
        sat.append(_combo_satiri(etiket, grup) if len(grup) >= 8 else f"• {etiket}: yeterli örnek yok (n={len(grup)}, en az 8)")
    sat.append(_combo_satiri("Referans: Rel +2", rel2_taban) if len(rel2_taban) >= 8 else f"• Referans Rel +2: yeterli örnek yok (n={len(rel2_taban)}, en az 8)")
    if len(trend_mom_hacim) >= 8 and len(rel2_taban) >= 8:
        if _hedef_orani(trend_mom_hacim, 5) <= _hedef_orani(rel2_taban, 5):
            sat.append("• UYARI: Trend + momentum + hacim üçlüsü referansı geçmiyor; güçlü AL gerekçesi sayılmamalı.")
        else:
            sat.append("• Üçlü referansı geçiyor; canlı eşik değişmeden bir rapor daha doğrulama beklenir.")

    rej=_rejim_kesifleri(tamam)
    if rej:
        sat += ["", "🌍 PİYASA REJİMİ"]
        for ad,n,o,t in rej:
            sat.append(f"• {ad}: n={n} | +%5 %{o:.1f} | ort. tepe %{t:+.2f}")

    if basarili and sonen:
        sat += ["", "↩️ +%5 YAPAN / SÖNEN AYRIMI"]
        ay=[]
        for ad,key in prof_fields + [("10dk mom","d10"),("BTC farkı","btc_fark3")]:
            a,b=_ortalama(basarili,key),_ortalama(sonen,key)
            ay.append((abs(a-b),ad,a,b))
        for _,ad,a,b in sorted(ay, reverse=True)[:4]:
            sat.append(f"• {ad}: +%5 {a:.2f} | sönen {b:.2f}")

    sat += ["", "📌 Motor sadece önerir; kodu otomatik değiştirmez. Bulgular 3 gün sonra yeniden sınanmalıdır."]
    mesaj="\n".join(sat)
    print(mesaj); telegram_gonder(mesaj)
    KESIF_META["son_rapor"] = planli_ts
    KESIF_META["son_planli_rapor_ts"] = planli_ts
    _kesif_meta_kaydet()


KESIF_KAYITLARI = _kesif_json_yukle(KESIF_DOSYA, [])
if not isinstance(KESIF_KAYITLARI, list):
    KESIF_KAYITLARI = []
KESIF_META = _kesif_json_yukle(KESIF_META_DOSYA, {})
if not isinstance(KESIF_META, dict):
    KESIF_META = {}
if not KESIF_META.get("baslangic"):
    KESIF_META["baslangic"] = time.time()
    KESIF_META["son_rapor"] = KESIF_META["baslangic"]
    _kesif_meta_kaydet()


def _uzun_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(UZUN_KESIF_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(UZUN_KESIF_DOSYA, "w", encoding="utf-8") as f:
            json.dump(UZUN_KAYITLARI[-UZUN_MAX_KAYIT:], f, ensure_ascii=False)
    except Exception as e:
        print("Uzun trend kayıtları yazılamadı:", e)


def _uzun_meta_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(UZUN_META_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(UZUN_META_DOSYA, "w", encoding="utf-8") as f:
            json.dump(UZUN_META, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Uzun trend meta yazılamadı:", e)


def uzun_kesif_toplu_baslat(adaylar, btc_d, piyasa_medyan1, piyasa_medyan3):
    """Tam taramada bütün uygun TRY coinlerini 12 saatte bir gölge kayda alır."""
    if not adaylar:
        return
    simdi = time.time()
    son_zaman = {}
    for k in reversed(UZUN_KAYITLARI[-5000:]):
        if str(k.get("kayit_tipi", "piyasa")) == "telegram_mesaj":
            continue
        symbol = k.get("symbol")
        if symbol and symbol not in son_zaman:
            son_zaman[symbol] = float(k.get("zaman", 0) or 0)

    eklendi = False
    for a in adaylar:
        symbol = a.get("symbol")
        giris = float(a.get("fiyat", 0) or 0)
        if not symbol or giris <= 0:
            continue
        if simdi - son_zaman.get(symbol, 0) < UZUN_ORNEKLEME_ARALIGI:
            continue
        teknik = a.get("teknik") or {}
        mikro = a.get("mikro") or {}
        adx = float(teknik.get("adx", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        rec = {
            "symbol": symbol,
            "zaman": simdi,
            "giris": giris,
            "max_getiri": 0.0,
            "min_getiri": 0.0,
            "son_getiri": None,
            "tamamlandi": False,
            "telegrama_gonderildi": False,
            "kayit_tipi": "piyasa",
            "kod_surumu": "V56",
            "piyasa_rejim": _rejim_etiketi(piyasa_medyan3),
            "btc_rejim": _rejim_etiketi(float(btc_d.get("3s", 0) or 0)),
            "piyasa_medyan1": round(float(piyasa_medyan1 or 0), 3),
            "piyasa_medyan3": round(float(piyasa_medyan3 or 0), 3),
            "btc1": round(float(btc_d.get("1s", 0) or 0), 3),
            "btc3": round(float(btc_d.get("3s", 0) or 0), 3),
            "hacim": float(a.get("hacim", 0) or 0),
            "degisim1": float(a.get("degisim1", 0) or 0),
            "degisim3": float(a.get("degisim3", 0) or 0),
            "degisim24": float(a.get("degisim24", 0) or 0),
            "radar": float(a.get("radar_skoru", 0) or 0),
            "genel": float(a.get("genel_skor", 0) or 0),
            "kalite": float(a.get("kalite_skoru", 0) or 0),
            "kod_kalite": float(a.get("kod_oneri_kalite", 0) or 0),
            "kod_genel": float(a.get("kod_oneri_genel_norm", 0) or 0),
            "kod_momentum_blok": float(a.get("kod_oneri_momentum_blok", 0) or 0),
            "devam": float(a.get("devam_gucu", 0) or 0),
            "kalicilik": float(a.get("kalicilik_skoru", 0) or 0),
            "lider": float(a.get("lider_skoru", 0) or 0),
            "btc_fark3": float(a.get("btc_fark3", 0) or 0),
            "coin_btc_60": round(
                float(a.get("degisim1", 0) or 0) - float(btc_d.get("1s", 0) or 0), 3
            ),
            "coin_piyasa_60": round(
                float(a.get("degisim1", 0) or 0) - float(piyasa_medyan1 or 0), 3
            ),
            "btc_guc": float(a.get("btc_guc_skoru", 0) or 0),
            "hacim_hiz": bool(a.get("hacim_hizlaniyor")),
            "momentum_hiz": bool(a.get("momentum_hizlaniyor")),
            "btc_fark_ac": bool(a.get("btc_farki_aciliyor")),
            "lider_guc": bool(a.get("lider_gucleniyor")),
            "adx": adx,
            "d3": d3,
            "d5": d5,
            "trend_cok_guclu": adx >= 30.0,
            "cift_momentum": d3 >= KOD_ONERI_D3_ESIK and d5 >= KOD_ONERI_D5_ESIK,
            "neden_ana_sayi": int(a.get("neden_ana_sayi", 0) or 0),
            "basamak": bool(a.get("basamakli_trend")),
            "zirve_yakin": bool(a.get("zirve_yakin")),
            "yeni_zirve": bool(a.get("yeni_zirve")),
            "satis_baskisi": bool(a.get("satis_baskisi")),
            "pozitif12_oran": float(a.get("pozitif12_oran", 0) or 0),
            "momentum6": float(a.get("momentum6", 0) or 0),
            "maks_saatlik": float(a.get("maks_saatlik", 0) or 0),
            "tek_saat_payi": float(a.get("tek_saat_payi", 0) or 0),
            "zirve_uzaklik12": float(a.get("zirve_uzaklik12", 0) or 0),
            "s49_aday": bool(a.get("assistant_ana_aday") or a.get("mikro_on_alarm")),
        }
        for saat, _ in UZUN_UFUKLAR:
            rec[f"getiri_{saat}s"] = None
        for hedef in UZUN_HEDEFLER:
            rec[f"hedef{hedef}_sure_sn"] = None
        UZUN_KAYITLARI.append(rec)
        son_zaman[symbol] = simdi
        eklendi = True
    if eklendi:
        del UZUN_KAYITLARI[:-UZUN_MAX_KAYIT]
        _uzun_kaydet()


def uzun_kesif_guncelle(ticker):
    if not UZUN_KAYITLARI:
        return
    simdi = time.time()
    fiyatlar = {}
    for coin in ticker:
        try:
            symbol = coin.get("pair", "")
            fiyat = float(coin.get("last", 0) or 0)
            if symbol and fiyat > 0:
                fiyatlar[symbol] = fiyat
        except Exception:
            pass
    degisti = False
    for k in UZUN_KAYITLARI:
        if k.get("tamamlandi"):
            continue
        fiyat = fiyatlar.get(k.get("symbol"))
        giris = float(k.get("giris", 0) or 0)
        if not fiyat or giris <= 0:
            continue
        getiri = _pct(fiyat, giris)
        eski_max = float(k.get("max_getiri", 0) or 0)
        eski_min = float(k.get("min_getiri", 0) or 0)
        yeni_max = max(eski_max, getiri)
        yeni_min = min(eski_min, getiri)
        if yeni_max != eski_max or yeni_min != eski_min:
            k["max_getiri"] = round(yeni_max, 3)
            k["min_getiri"] = round(yeni_min, 3)
            degisti = True
        gecen = simdi - float(k.get("zaman", simdi) or simdi)
        for hedef in UZUN_HEDEFLER:
            alan = f"hedef{hedef}_sure_sn"
            if k.get(alan) is None and getiri >= hedef:
                k[alan] = round(gecen, 1)
                degisti = True
        for saat, sure in UZUN_UFUKLAR:
            alan = f"getiri_{saat}s"
            if k.get(alan) is None and gecen >= sure:
                k[alan] = round(getiri, 3)
                degisti = True
        if gecen >= UZUN_IZLEME_SURESI:
            k["son_getiri"] = round(getiri, 3)
            k["getiri_48s"] = round(getiri, 3)
            tepe = float(k.get("max_getiri", 0) or 0)
            k["geri_verme_orani"] = round(max(0.0, (tepe - getiri) / tepe * 100.0), 1) if tepe > 0 else 0.0
            k["tamamlandi"] = True
            k["tamamlanma_zamani"] = simdi
            degisti = True
    if degisti:
        _uzun_kaydet()


def uzun_kesif_telegram_isaretle(aday):
    symbol = aday.get("symbol")
    if not symbol:
        return
    simdi = time.time()
    degisti = False
    for k in reversed(UZUN_KAYITLARI[-2000:]):
        if str(k.get("kayit_tipi", "piyasa")) == "telegram_mesaj":
            continue
        if k.get("symbol") != symbol:
            continue
        if simdi - float(k.get("zaman", 0) or 0) > UZUN_ORNEKLEME_ARALIGI:
            break
        k["telegrama_gonderildi"] = True
        k["telegram_gonderim_zamani"] = simdi
        k["mesaj_kapisi"] = str(aday.get("mesaj_kapisi", ""))
        degisti = True
        break

    # Başlık ve nedenlerin uzun performansı, 12 saatlik piyasa örneğinin değil
    # kullanıcının gördüğü gerçek Telegram giriş fiyatının üzerinden ölçülür.
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    giris = float(aday.get("fiyat", 0) or 0)
    if giris > 0:
        adx = float(teknik.get("adx", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        rec = {
            "symbol": symbol,
            "zaman": simdi,
            "giris": giris,
            "max_getiri": 0.0,
            "min_getiri": 0.0,
            "son_getiri": None,
            "tamamlandi": False,
            "telegrama_gonderildi": True,
            "telegram_gonderim_zamani": simdi,
            "kayit_tipi": "telegram_mesaj",
            "mesaj_kapisi": str(aday.get("mesaj_kapisi", "")),
        "s49_akis": aday.get("s49_akis"),
        "s49_buyuk_eski": aday.get("s49_buyuk_eski"),
        "s49_buyuk_yeni": aday.get("s49_buyuk_yeni"),
        "s49_seviye": aday.get("s49_seviye"),
        "s49_profil": ("ust" if aday.get("s49_seviye") == 1 else "elit") if aday.get("mesaj_kapisi") == "s49_ust_duzey" else None,
            "kod_surumu": "V56",
            "hacim": float(aday.get("hacim", 0) or 0),
            "degisim1": float(aday.get("degisim1", 0) or 0),
            "degisim3": float(aday.get("degisim3", 0) or 0),
            "degisim24": float(aday.get("degisim24", 0) or 0),
            "radar": float(aday.get("radar_skoru", 0) or 0),
            "genel": float(aday.get("genel_skor", 0) or 0),
            "kalite": float(aday.get("kalite_skoru", 0) or 0),
            "kod_kalite": float(aday.get("kod_oneri_kalite", 0) or 0),
            "kod_genel": float(aday.get("kod_oneri_genel_norm", 0) or 0),
            "kod_momentum_blok": float(aday.get("kod_oneri_momentum_blok", 0) or 0),
            "devam": float(aday.get("devam_gucu", 0) or 0),
            "kalicilik": float(aday.get("kalicilik_skoru", 0) or 0),
            "lider": float(aday.get("lider_skoru", 0) or 0),
            "btc_fark3": float(aday.get("btc_fark3", 0) or 0),
            "hacim_hiz": bool(aday.get("hacim_hizlaniyor")),
            "momentum_hiz": bool(aday.get("momentum_hizlaniyor")),
            "btc_fark_ac": bool(aday.get("btc_farki_aciliyor")),
            "lider_guc": bool(aday.get("lider_gucleniyor")),
            "adx": adx,
            "d3": d3,
            "d5": d5,
            "trend_cok_guclu": adx >= 30.0,
            "cift_momentum": d3 >= KOD_ONERI_D3_ESIK and d5 >= KOD_ONERI_D5_ESIK,
            "neden_ana_sayi": int(aday.get("neden_ana_sayi", 0) or 0),
        }
        for saat, _ in UZUN_UFUKLAR:
            rec[f"getiri_{saat}s"] = None
        for hedef in UZUN_HEDEFLER:
            rec[f"hedef{hedef}_sure_sn"] = None
        UZUN_KAYITLARI.append(rec)
        del UZUN_KAYITLARI[:-UZUN_MAX_KAYIT]
        degisti = True
    if degisti:
        _uzun_kaydet()


def _uzun_benzersiz_hareketler(kayitlar):
    hareketler = []
    son = {}
    for k in sorted(kayitlar, key=lambda x: float(x.get("zaman", 0) or 0)):
        symbol = k.get("symbol")
        zaman = float(k.get("zaman", 0) or 0)
        onceki = son.get(symbol)
        if onceki is None or zaman - float(onceki.get("ilk_zaman", 0) or 0) >= UZUN_IZLEME_SURESI:
            h = dict(k)
            h["ilk_zaman"] = zaman
            hareketler.append(h)
            son[symbol] = h
            continue
        onceki["max_getiri"] = max(float(onceki.get("max_getiri", 0) or 0), float(k.get("max_getiri", 0) or 0))
        onceki["min_getiri"] = min(float(onceki.get("min_getiri", 0) or 0), float(k.get("min_getiri", 0) or 0))
        onceki["telegrama_gonderildi"] = bool(onceki.get("telegrama_gonderildi") or k.get("telegrama_gonderildi"))
        for hedef in UZUN_HEDEFLER:
            alan = f"hedef{hedef}_sure_sn"
            degerler = [x for x in (onceki.get(alan), k.get(alan)) if x is not None]
            onceki[alan] = min(degerler) if degerler else None
    return hareketler


def _uzun_oran(grup, hedef):
    return sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= hedef) / len(grup) * 100.0 if grup else 0.0


def _uzun_istikrarli_mi(x):
    geri_verme = x.get("geri_verme_orani")
    geri_verme = 100.0 if geri_verme is None else float(geri_verme)
    return (
        float(x.get("max_getiri", 0) or 0) >= 20.0
        and float(x.get("getiri_24s", 0) or 0) >= 10.0
        and float(x.get("getiri_48s", 0) or 0) >= 10.0
        and geri_verme <= 50.0
    )


def _uzun_sonen_mi(x):
    return (
        float(x.get("max_getiri", 0) or 0) >= 20.0
        and (
            float(x.get("getiri_48s", 0) or 0) <= 5.0
            or float(x.get("geri_verme_orani", 0) or 0) >= 70.0
        )
    )


def _uzun_baslik_performans_satirlari(tamam):
    """Telegram başlıklarının 48 saatlik zirve ve kalıcılığını karşılaştırır."""
    mesajlanan = [x for x in tamam if x.get("telegrama_gonderildi")]
    satirlar = ["", "🏆 BAŞLIKLARIN 48 SAATLİK ZİRVE/KALICILIK TESTİ"]
    if not mesajlanan:
        satirlar.append("• Tamamlanmış Telegram mesajı yok.")
        return satirlar

    basliklar = [
        ("guclu_erken", "🚨 Güçlü Erken"),
        ("mikro_erken", "🌱 Mikro Erken"),
        ("v_donus", "✅ V Dönüş"),
        ("secili_al", "🟢 Seçili AL"),
        ("s49_ust_duzey", "💎 S49 Üst Düzey Fırsat"),
        ("s49_firsat", "⚡ S49 Fırsat"),
        ("dusen_piyasa_firsati", "🔻 Düşen Piyasa Fırsatı"),
        ("v12_kurtarma", "🛟 V12 Teyitli Fırsat"),
        ("ath", "🔥 ATH Benzeri"),
    ]
    sonuclar = []
    for anahtar, etiket in basliklar:
        grup = [x for x in mesajlanan if str(x.get("mesaj_kapisi", "")) == anahtar]
        if not grup:
            satirlar.append(f"• {etiket}: veri yok")
            continue
        n = len(grup)
        tepeler = [float(x.get("max_getiri", 0) or 0) for x in grup]
        p20 = _uzun_oran(grup, 20)
        p40 = _uzun_oran(grup, 40)
        p60 = _uzun_oran(grup, 60)
        ist = sum(1 for x in grup if _uzun_istikrarli_mi(x)) / n * 100.0
        son = sum(1 for x in grup if _uzun_sonen_mi(x)) / n * 100.0
        medyan = statistics.median(tepeler)
        ort = sum(tepeler) / n
        satirlar.append(
            f"• {etiket}: n={n} | +%20 %{p20:.1f} | +%40 %{p40:.1f} | +%60 %{p60:.1f} | "
            f"istikrarlı +%20 %{ist:.1f} | sönme %{son:.1f} | zirve medyan %{medyan:+.1f} / ort. %{ort:+.1f}"
        )
        sonuclar.append((n, p20, ist, medyan, -son, etiket))

    yeterli = [x for x in sonuclar if x[0] >= 5]
    if yeterli:
        n, p20, ist, medyan, _, etiket = max(yeterli, key=lambda x: (x[2], x[1], x[3], x[4], x[0]))
        satirlar.append(
            f"• Kalıcı uzun başlık lideri: {etiket} | n={n} | +%20 %{p20:.1f} | "
            f"istikrarlı +%20 %{ist:.1f} | medyan zirve %{medyan:+.1f}"
        )
    else:
        satirlar.append("• Kalıcı başlık lideri için her başlıkta en az 5 tamamlanmış mesaj bekleniyor.")
    return satirlar


def _uzun_neden_performans_satirlari(tamam):
    """V24 sonrası gerçek mesajlarda uzun koşuyu taşıyan nedenleri ayrı ölçer."""
    mesajlanan = [
        x for x in tamam
        if x.get("telegrama_gonderildi") and str(x.get("kod_surumu", "")) in {"V24", "V25", "V26", "V27", "V28", "V29", "V30", "V31", "V32", "V54", "V55", "V56"}
    ]
    satirlar = ["", "🧬 UZUN KOŞUDA NEDEN/KOMBİNASYON TESTİ [V24+]"]
    if len(mesajlanan) < 8:
        satirlar.append(
            f"• V24 sonrası 48 saati tamamlayan mesaj n={len(mesajlanan)}; güvenilir test için en az 8 bekleniyor."
        )
        return satirlar

    def cift(x):
        return bool(x.get("cift_momentum")) or (
            float(x.get("d3", 0) or 0) >= KOD_ONERI_D3_ESIK
            and float(x.get("d5", 0) or 0) >= KOD_ONERI_D5_ESIK
        )

    def trend(x):
        return bool(x.get("trend_cok_guclu")) or float(x.get("adx", 0) or 0) >= 30.0

    def secili(x):
        return str(x.get("mesaj_kapisi", "")) == "secili_al"

    testler = [
        ("Trend çok güçlü", trend),
        ("Çift momentum", cift),
        ("Lider güçleniyor", lambda x: bool(x.get("lider_guc"))),
        ("Hacim hızlanıyor", lambda x: bool(x.get("hacim_hiz"))),
        ("BTC farkı açılıyor", lambda x: bool(x.get("btc_fark_ac"))),
        ("Seçili AL + çift momentum", lambda x: secili(x) and cift(x)),
        ("Seçili AL + trend + çift momentum", lambda x: secili(x) and trend(x) and cift(x)),
        ("Seçili AL + çift momentum + lider", lambda x: secili(x) and cift(x) and bool(x.get("lider_guc"))),
    ]
    sonuclar = []
    for etiket, kosul in testler:
        grup = [x for x in mesajlanan if kosul(x)]
        if len(grup) < 5:
            continue
        tepeler = [float(x.get("max_getiri", 0) or 0) for x in grup]
        p20 = _uzun_oran(grup, 20)
        p40 = _uzun_oran(grup, 40)
        ist = sum(1 for x in grup if _uzun_istikrarli_mi(x)) / len(grup) * 100.0
        son = sum(1 for x in grup if _uzun_sonen_mi(x)) / len(grup) * 100.0
        medyan = statistics.median(tepeler)
        sonuclar.append((ist, p20, p40, medyan, -son, len(grup), etiket))
    if not sonuclar:
        satirlar.append("• Aynı neden/kombinasyonda en az 5 mesaj henüz oluşmadı.")
        return satirlar
    for ist, p20, p40, medyan, eksi_son, n, etiket in sorted(sonuclar, reverse=True)[:6]:
        satirlar.append(
            f"• {etiket}: n={n} | +%20 %{p20:.1f} | +%40 %{p40:.1f} | "
            f"istikrarlı %{ist:.1f} | sönme %{-eksi_son:.1f} | medyan zirve %{medyan:+.1f}"
        )
    yeterli = [x for x in sonuclar if x[5] >= 8]
    if yeterli:
        ist, p20, _, medyan, eksi_son, n, etiket = max(
            yeterli, key=lambda x: (x[0], x[1], x[2], x[3], x[4], x[5])
        )
        satirlar.append(
            f"• Uzun koşu lideri: {etiket} | n={n} | +%20 %{p20:.1f} | "
            f"istikrarlı %{ist:.1f} | sönme %{-eksi_son:.1f} | medyan %{medyan:+.1f}"
        )
    else:
        satirlar.append("• Uzun koşu lideri için aynı kalıpta en az 8 mesaj bekleniyor.")
    satirlar.append("• Kısa +%5 lideriyle uzun koşu lideri ayrı tutulur; biri diğerinin yerine geçmez.")
    return satirlar


def _uzun_kural_adaylari(grup, hedef=20):
    """Eski %70 / yeni %30 ayrımında iki tarafta da çalışan kuralları bulur."""
    if len(grup) < 40:
        return []
    sirali = sorted(grup, key=lambda x: float(x.get("zaman", 0) or 0))
    kes = max(28, int(len(sirali) * 0.70))
    egitim, dogrulama = sirali[:kes], sirali[kes:]
    if len(dogrulama) < 10:
        return []

    def quantile(veri, alan, q):
        degerler = sorted(float(x.get(alan, 0) or 0) for x in veri)
        if not degerler:
            return 0.0
        konum = (len(degerler) - 1) * q
        alt = int(konum)
        ust = min(alt + 1, len(degerler) - 1)
        agirlik = konum - alt
        return degerler[alt] * (1.0 - agirlik) + degerler[ust] * agirlik

    baz_e = _uzun_oran(egitim, hedef)
    baz_d = _uzun_oran(dogrulama, hedef)
    sartlar = []
    for ad, alan in [
        ("Hacim", "hacim"), ("1s momentum", "degisim1"), ("3s momentum", "degisim3"),
        ("24s hareket", "degisim24"), ("Radar", "radar"), ("Lider", "lider"),
        ("BTC farkı", "btc_fark3"), ("Coin-BTC 60dk", "coin_btc_60"),
        ("Coin-piyasa 60dk", "coin_piyasa_60"), ("Genel skor", "genel"),
        ("Pozitif saat oranı", "pozitif12_oran"), ("6s momentum", "momentum6"),
        ("Tek saate sıkışma payı", "tek_saat_payi"), ("Zirveye uzaklık", "zirve_uzaklik12"),
    ]:
        q25 = quantile(egitim, alan, 0.25)
        q50 = quantile(egitim, alan, 0.50)
        q75 = quantile(egitim, alan, 0.75)
        for esik in sorted(set((q25, q50, q75))):
            for yon in (">=", "<"):
                sartlar.append({"ad": ad, "alan": alan, "esik": esik, "yon": yon, "tip": "num"})
        if q75 > q25:
            sartlar.append({"ad": ad, "alan": alan, "alt": q25, "ust": q75, "yon": "bant", "tip": "band"})
    for ad, alan in [
        ("Hacim hızlanıyor", "hacim_hiz"), ("Momentum hızlanıyor", "momentum_hiz"),
        ("BTC farkı açılıyor", "btc_fark_ac"), ("Lider güçleniyor", "lider_guc"),
        ("Basamaklı trend", "basamak"), ("S49 adayı", "s49_aday"),
    ]:
        sartlar.append({"ad": ad, "alan": alan, "esik": True, "yon": "=", "tip": "bool"})

    def uygun(x, sart):
        if sart["tip"] == "bool":
            return bool(x.get(sart["alan"]))
        deger = float(x.get(sart["alan"], 0) or 0)
        if sart["tip"] == "band":
            return sart["alt"] <= deger <= sart["ust"]
        return deger >= sart["esik"] if sart["yon"] == ">=" else deger < sart["esik"]

    tekler = []
    for sart in sartlar:
        e = [x for x in egitim if uygun(x, sart)]
        d = [x for x in dogrulama if uygun(x, sart)]
        if len(e) < 10 or len(d) < 5 or len(e) > len(egitim) * 0.85:
            continue
        oe, od = _uzun_oran(e, hedef), _uzun_oran(d, hedef)
        le, ld = oe - baz_e, od - baz_d
        if le >= 3.0 and ld >= 2.0:
            tekler.append({"sartlar": [sart], "oran_e": oe, "oran_d": od, "n_e": len(e), "n_d": len(d), "lift": min(le, ld)})

    ikililer = []
    en_iyi_sartlar = [x["sartlar"][0] for x in sorted(tekler, key=lambda z: z["lift"], reverse=True)[:8]]
    for i in range(len(en_iyi_sartlar)):
        for j in range(i + 1, len(en_iyi_sartlar)):
            s1, s2 = en_iyi_sartlar[i], en_iyi_sartlar[j]
            if s1["alan"] == s2["alan"]:
                continue
            e = [x for x in egitim if uygun(x, s1) and uygun(x, s2)]
            d = [x for x in dogrulama if uygun(x, s1) and uygun(x, s2)]
            if len(e) < 8 or len(d) < 5:
                continue
            oe, od = _uzun_oran(e, hedef), _uzun_oran(d, hedef)
            le, ld = oe - baz_e, od - baz_d
            if le >= 5.0 and ld >= 3.0:
                ikililer.append({"sartlar": [s1, s2], "oran_e": oe, "oran_d": od, "n_e": len(e), "n_d": len(d), "lift": min(le, ld)})
    return sorted(tekler + ikililer, key=lambda z: (len(z["sartlar"]), z["lift"]), reverse=True)[:6]


def _uzun_sart_metni(sart):
    if sart["tip"] == "bool":
        return sart["ad"]
    if sart["tip"] == "band":
        return f"{sart['ad']} {float(sart['alt']):.2f}–{float(sart['ust']):.2f}"
    return f"{sart['ad']} {sart['yon']} {float(sart['esik']):.2f}"


def _uzun_oneri_durumlari(kurallar):
    onceki = UZUN_META.get("oneriler", {}) if isinstance(UZUN_META.get("oneriler", {}), dict) else {}
    yeni = {}
    sonuc = []
    for kural in kurallar:
        imza = "+".join(f"{s['alan']}:{s['yon']}" for s in kural["sartlar"])
        seri = int((onceki.get(imza) or {}).get("seri", 0) or 0) + 1
        durum = "BONUS ADAYI" if seri >= 3 else ("GÖLGE TEST" if seri >= 2 else "İZLE")
        yeni[imza] = {"seri": seri, "durum": durum, "son_gorulme": time.time()}
        sonuc.append((durum, seri, kural))
    UZUN_META["oneriler"] = yeni
    return sonuc


def _uzun_planli_rapor(simdi):
    if simdi < UZUN_ILK_RAPOR_TS:
        return False, UZUN_ILK_RAPOR_TS
    idx = int((simdi - UZUN_ILK_RAPOR_TS) // UZUN_RAPOR_ARALIGI)
    planli = UZUN_ILK_RAPOR_TS + idx * UZUN_RAPOR_ARALIGI
    return float(UZUN_META.get("son_planli_rapor_ts", 0) or 0) < planli, planli


def uzun_trend_raporu_gerekirse_gonder():
    simdi = time.time()
    gonder, planli = _uzun_planli_rapor(simdi)
    if not gonder:
        return
    bas = planli - UZUN_RAPOR_ARALIGI
    ham = [
        x for x in UZUN_KAYITLARI
        if x.get("tamamlandi")
        and str(x.get("kayit_tipi", "piyasa")) != "telegram_mesaj"
        and float(x.get("zaman", 0) or 0) >= bas
    ]
    mesaj_tamam = [
        x for x in UZUN_KAYITLARI
        if x.get("tamamlandi")
        and str(x.get("kayit_tipi", "")) == "telegram_mesaj"
        and float(x.get("zaman", 0) or 0) >= bas
    ]
    tamam = _uzun_benzersiz_hareketler(ham)
    if len(tamam) < 20:
        mesaj = (
            "🌊 S49 UZUN TREND + BÜYÜK HAREKET KEŞFİ\n\n"
            f"48 saati tamamlayan benzersiz hareket: {len(tamam)}\n"
            "Yeterli örnek yok; ilk güvenilir rapor için en az 20 hareket bekleniyor.\n"
            "Motor arka planda izlemeye devam ediyor; AL mesajlarını değiştirmez."
        )
        print(mesaj); telegram_gonder(mesaj)
        UZUN_META["son_planli_rapor_ts"] = planli
        _uzun_meta_kaydet()
        return

    istikrarli = [x for x in tamam if _uzun_istikrarli_mi(x)]
    sonen = [x for x in tamam if _uzun_sonen_mi(x)]
    telegram_buyuk = [x for x in tamam if x.get("telegrama_gonderildi") and float(x.get("max_getiri", 0) or 0) >= 20]
    kacan_buyuk = [x for x in tamam if not x.get("telegrama_gonderildi") and float(x.get("max_getiri", 0) or 0) >= 20]
    en_iyiler = sorted(tamam, key=lambda x: float(x.get("max_getiri", 0) or 0), reverse=True)[:5]

    sat = [
        "🌊 S49 UZUN TREND + BÜYÜK HAREKET KEŞFİ",
        "",
        f"48 saati tamamlayan benzersiz hareket: {len(tamam)}",
        f"İstikrarlı +%20 hareket: {len(istikrarli)} | +%20 görüp sönen: {len(sonen)}",
    ]
    for hedef in UZUN_HEDEFLER:
        sat.append(f"• +%{hedef}: {sum(1 for x in tamam if float(x.get('max_getiri', 0) or 0) >= hedef)}/{len(tamam)} (%{_uzun_oran(tamam, hedef):.1f})")
    sat += [
        "",
        "📨 BÜYÜK HAREKET YAKALAMA",
        f"• Telegram'ın yakaladığı +%20: {len(telegram_buyuk)}",
        f"• Arka planda bulunup mesajlanmayan +%20: {len(kacan_buyuk)}",
        f"• +%20 yakalama oranı: %{(len(telegram_buyuk) / (len(telegram_buyuk) + len(kacan_buyuk)) * 100.0) if (telegram_buyuk or kacan_buyuk) else 0.0:.1f}",
        "",
        "🏆 EN ÇOK GİDENLER",
    ]
    for x in en_iyiler:
        coin = str(x.get("symbol", "")).replace("TRY", "")
        sat.append(
            f"• {coin}: tepe %{float(x.get('max_getiri', 0) or 0):+.1f} | "
            f"24s %{float(x.get('getiri_24s', 0) or 0):+.1f} | 48s %{float(x.get('getiri_48s', 0) or 0):+.1f}"
        )

    # V24'ten itibaren gerçek Telegram giriş fiyatıyla açılan ayrı 48s kayıtları
    # kullanılır. İlk geçiş raporunda eski işaretli piyasa kayıtları geriye dönük referanstır.
    sat.extend(_uzun_baslik_performans_satirlari(mesaj_tamam if mesaj_tamam else tamam))

    sat += ["", "⚖️ İSTİKRARLI +%20 / +%20 GÖRÜP SÖNEN AYRIMI"]
    if len(istikrarli) >= 5 and len(sonen) >= 5:
        kalemler = []
        for ad, alan in [
            ("Hacim", "hacim"), ("1s momentum", "degisim1"), ("3s momentum", "degisim3"),
            ("24s hareket", "degisim24"), ("Radar", "radar"), ("Lider", "lider"),
            ("BTC farkı", "btc_fark3"), ("Coin-BTC 60dk", "coin_btc_60"),
            ("Coin-piyasa 60dk", "coin_piyasa_60"), ("Pozitif saat oranı", "pozitif12_oran"),
            ("6s momentum", "momentum6"), ("Tek saate sıkışma payı", "tek_saat_payi"),
            ("Zirveye uzaklık", "zirve_uzaklik12"),
        ]:
            a = sum(float(x.get(alan, 0) or 0) for x in istikrarli) / len(istikrarli)
            b = sum(float(x.get(alan, 0) or 0) for x in sonen) / len(sonen)
            olcek = max(1.0, (abs(a) + abs(b)) / 2.0)
            kalemler.append((abs(a - b) / olcek, ad, a, b))
        for _, ad, a, b in sorted(kalemler, reverse=True)[:6]:
            sat.append(f"• {ad}: istikrarlı {a:.2f} | sönen {b:.2f}")
        sat.append("• Böylece yalnız +%20'yi görmek değil, 24–48 saatte kazancı korumak ayrıca ölçülür.")
    else:
        sat.append(
            f"• Örnek yetersiz: istikrarlı n={len(istikrarli)}, sönen n={len(sonen)}; iki grupta da en az 5 bekleniyor."
        )

    sat.extend(_uzun_neden_performans_satirlari(mesaj_tamam))

    topn = max(5, int(round(len(tamam) * 0.20)))
    ust = sorted(tamam, key=lambda x: float(x.get("max_getiri", 0) or 0), reverse=True)[:topn]
    diger = sorted(tamam, key=lambda x: float(x.get("max_getiri", 0) or 0), reverse=True)[topn:]
    farklar = []
    for ad, alan in [
        ("Hacim", "hacim"), ("1s momentum", "degisim1"), ("3s momentum", "degisim3"),
        ("Radar", "radar"), ("Lider", "lider"), ("BTC farkı", "btc_fark3"),
        ("Coin-BTC 60dk", "coin_btc_60"), ("Coin-piyasa 60dk", "coin_piyasa_60"),
        ("Pozitif saat oranı", "pozitif12_oran"), ("6s momentum", "momentum6"),
        ("Tek saate sıkışma payı", "tek_saat_payi"), ("Zirveye uzaklık", "zirve_uzaklik12"),
    ]:
        a = sum(float(x.get(alan, 0) or 0) for x in ust) / len(ust) if ust else 0.0
        b = sum(float(x.get(alan, 0) or 0) for x in diger) / len(diger) if diger else 0.0
        farklar.append((abs(a - b) / (abs(b) + 1.0), ad, a, b))
    sat += ["", "🔎 EN GÜÇLÜ %20 BAŞLANGIÇ PROFİLİ"]
    for _, ad, a, b in sorted(farklar, reverse=True)[:4]:
        sat.append(f"• {ad}: üst grup {a:.2f} | diğerleri {b:.2f}")

    kurallar = _uzun_kural_adaylari(tamam, 20)
    sat += ["", "🧠 DOĞRULAMALI KOD ÖNERİLERİ (+%20 / 48s)"]
    if not kurallar:
        sat.append("• Eğitim ve sonraki doğrulama bölümünde birlikte güçlenen yeterli kural yok.")
    else:
        for durum, seri, kural in _uzun_oneri_durumlari(kurallar):
            metin = " + ".join(_uzun_sart_metni(s) for s in kural["sartlar"])
            sat.append(
                f"• {durum} ({seri}/3): {metin} | "
                f"eski veri +%20 %{kural['oran_e']:.1f} (n={kural['n_e']}) | "
                f"yeni veri %{kural['oran_d']:.1f} (n={kural['n_d']})"
            )
        sat.append("• Aynı kural 3 ayrı raporda doğrulanmadan Uzun Koşucu mesajı veya AL kapısı açılmaz.")

    buyuk60 = [x for x in tamam if float(x.get("max_getiri", 0) or 0) >= 60]
    sat += ["", "🚀 +%60 / +%70 ÖZEL İNCELEME"]
    if len(buyuk60) < 5:
        sat.append(f"• +%60 gören n={len(buyuk60)}; güvenilir ortak özellik için en az 5 benzersiz hareket bekleniyor.")
    else:
        for ad, alan in [("Hacim", "hacim"), ("3s momentum", "degisim3"), ("Radar", "radar"), ("Lider", "lider"), ("BTC farkı", "btc_fark3")]:
            a = sum(float(x.get(alan, 0) or 0) for x in buyuk60) / len(buyuk60)
            bgr = [x for x in tamam if x not in buyuk60]
            b = sum(float(x.get(alan, 0) or 0) for x in bgr) / len(bgr) if bgr else 0.0
            sat.append(f"• {ad}: +%60 grubu {a:.2f} | diğerleri {b:.2f}")
    sat += ["", "📌 Bu motor yalnız öğrenir; AL kodunu veya Telegram kapılarını otomatik değiştirmez."]
    mesaj = "\n".join(sat)
    print(mesaj); telegram_gonder(mesaj)
    UZUN_META["son_planli_rapor_ts"] = planli
    _uzun_meta_kaydet()


UZUN_KAYITLARI = _kesif_json_yukle(UZUN_KESIF_DOSYA, [])
if not isinstance(UZUN_KAYITLARI, list):
    UZUN_KAYITLARI = []
UZUN_META = _kesif_json_yukle(UZUN_META_DOSYA, {})
if not isinstance(UZUN_META, dict):
    UZUN_META = {}


def _al_ogrenme_yukle():
    try:
        if os.path.exists(AL_OGRENME_DOSYA):
            with open(AL_OGRENME_DOSYA, "r", encoding="utf-8") as f:
                veri = json.load(f)
                if isinstance(veri, list):
                    return veri
    except Exception as e:
        print("AL öğrenme dosyası okunamadı:", e)
    return []


def _al_ogrenme_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(AL_OGRENME_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        # Kümülatif öğrenme için geniş geçmiş tut.
        with open(AL_OGRENME_DOSYA, "w", encoding="utf-8") as f:
            json.dump(AL_OGRENME_KAYITLARI[-20000:], f, ensure_ascii=False)
    except Exception as e:
        print("AL öğrenme dosyası yazılamadı:", e)


def al_ogrenme_baslat(
    aday, btc_d, piyasa_fiyatlari, piyasa_medyan3, btc_giris,
    kayit_tipi="telegram",
):
    _qrecord(aday.get("symbol"), aday.get("fiyat"), str(aday.get("mesaj_kapisi") or "AL")+"/"+str(aday.get("s49_seviye") or ""), "live" if kayit_tipi=="telegram" else "shadow", _qfeatures(aday))
    symbol = aday.get("symbol")
    giris = float(aday.get("fiyat", 0) or 0)
    if not symbol or giris <= 0:
        return

    # Aynı aktif Telegram veya aynı gölge yolu için ikinci öğrenme kaydı açma.
    # Gölge kaydı gerçek Telegram AL takibini engellemez.
    for k in reversed(AL_OGRENME_KAYITLARI[-100:]):
        if (
            k.get("symbol") == symbol
            and not k.get("tamamlandi")
            and str(k.get("kayit_tipi", "telegram")) == str(kayit_tipi)
            and (aday.get("mesaj_kapisi") != "v12_kurtarma" or k.get("mesaj_kapisi") == "v12_kurtarma")
        ):
            return

    simdi = time.time()
    teknik = aday.get("teknik") or {}
    kayit = {
        "symbol": symbol,
        "zaman": simdi,
        "giris": giris,
        "max_getiri": 0.0,
        "min_getiri": 0.0,
        "son_getiri": None,
        "hedef2_sure_sn": None,
        "hedef3_sure_sn": None,
        "hedef4_sure_sn": None,
        "hedef5_sure_sn": None,
        "hedef7_sure_sn": None,
        "hedef20_sure_sn": None,
        "tamamlandi": False,
        "kar_mesaji_gonderildi": kayit_tipi != "telegram",
        "hedef_plani": "s49_3_5_7" if kayit_tipi == "telegram" else None,
        "bildirilen_hedefler": [],
        "kayit_tipi": str(kayit_tipi),
        "btc_rejim": _rejim_etiketi(btc_d.get("3s", 0)),
        "btc_3s": round(float(btc_d.get("3s", 0) or 0), 3),
        "piyasa_rejim": _rejim_etiketi(piyasa_medyan3),
        "piyasa_medyan_3s": round(float(piyasa_medyan3 or 0), 3),
        "piyasa_giris_fiyatlari": piyasa_fiyatlari,
        "btc_giris": float(btc_giris or 0),
        "ai": float(aday.get("ai_skoru", 0) or 0),
        "erken": float(aday.get("erken_puan", 0) or 0),
        "giris_skoru": float(aday.get("giris_kalitesi", 0) or 0),
        "devam": float(aday.get("devam_gucu", 0) or 0),
        "kalicilik": float(aday.get("kalicilik_skoru", 0) or 0),
        "kategori": aday.get("radar_kategori", ""),
        "mesaj_kapisi": str(aday.get("mesaj_kapisi", "")),
        "s49_akis": aday.get("s49_akis"),
        "s49_buyuk_eski": aday.get("s49_buyuk_eski"),
        "s49_buyuk_yeni": aday.get("s49_buyuk_yeni"),
        "s49_seviye": aday.get("s49_seviye"),
        "s49_profil": ("ust" if aday.get("s49_seviye") == 1 else "elit") if aday.get("mesaj_kapisi") == "s49_ust_duzey" else None,
        "s49_firsat_mesaj": bool(aday.get("s49_firsat_mesaj")),
        "s49_firsat_rel60": bool(aday.get("s49_firsat_rel60")),
        "s49_firsat_devam": bool(aday.get("s49_firsat_devam")),
        "s49_ust_duzey_firsat": bool(aday.get("s49_ust_duzey_firsat")),
        "s49_ust_duzey_destek": int(aday.get("s49_ust_duzey_destek", 0) or 0),
        "s49_ust_duzey_toplam_destek": int(aday.get("s49_ust_duzey_toplam_destek", 0) or 0),
        "s49_ust_duzey_doygunluk": bool(aday.get("s49_ust_duzey_doygunluk")),
        "s49_guclu_devam": bool(aday.get("s49_guclu_devam")),
        "kod_kalite": float(aday.get("kod_oneri_kalite", 0) or 0),
        "kod_genel": float(aday.get("kod_oneri_genel_norm", 0) or 0),
        "kod_momentum": float(aday.get("kod_oneri_momentum_kalite", 0) or 0),
        "kod_momentum_blok": float(aday.get("kod_oneri_momentum_blok", 0) or 0),
        "radar": float(aday.get("radar_skoru", 0) or 0),
        "lider": float(aday.get("lider_skoru", 0) or 0),
        "btc_fark3": float(aday.get("btc_fark3", 0) or 0),
        "adx": float(teknik.get("adx", 0) or 0),
        "rsi": float(teknik.get("rsi", 0) or 0),
        "hacim": float(aday.get("hacim", 0) or 0),
        "d3": float((aday.get("mikro") or {}).get("d3", 0) or 0),
        "d5": float((aday.get("mikro") or {}).get("d5", 0) or 0),
        "trend_cok_guclu": float(teknik.get("adx", 0) or 0) >= 30.0,
        "cift_momentum": (
            float((aday.get("mikro") or {}).get("d3", 0) or 0) >= KOD_ONERI_D3_ESIK
            and float((aday.get("mikro") or {}).get("d5", 0) or 0) >= KOD_ONERI_D5_ESIK
        ),
        "momentum_hizlaniyor": bool(aday.get("momentum_hizlaniyor")),
        "lider_gucleniyor": bool(aday.get("lider_gucleniyor")),
        "hacim_hizlaniyor": bool(aday.get("hacim_hizlaniyor")),
        "btc_farki_aciliyor": bool(aday.get("btc_farki_aciliyor")),
        "neden_ana_sayi": int(aday.get("neden_ana_sayi", 0) or 0),
        "kod_surumu": "V56",
        "sinyal_event_id": aday.get("_sinyal_event_id"),
        "gec_kalma_ilk_fiyat": float(aday.get("gec_kalma_ilk_fiyat", giris) or giris),
        "gec_kalma_getiri": float(aday.get("gec_kalma_getiri", 0) or 0),
        "gec_kalma_canli_kabul": bool(aday.get("gec_kalma_canli_kabul", True)),
        # 60dk göreceli güç bonusu AL filtresi değildir; yalnız ölçüm/öncelik bilgisidir.
        "goreceli_guc_bonus": int(aday.get("goreceli_guc_bonus", 0) or 0),
        "coin_btc_60": round(float(aday.get("coin_btc_60", 0) or 0), 3),
        "coin_piyasa_60": round(float(aday.get("coin_piyasa_60", 0) or 0), 3),
        "rel60_birlesik_uygun": bool(aday.get("kod_oneri_rel60_uygun")),
        "rel60_birlesik_bonus": float(aday.get("kod_oneri_rel60_bonus", 0) or 0),
        "haftalik_golge_adx_ok": bool(aday.get("haftalik_golge_adx_ok")),
        "haftalik_golge_guc_ok": bool(aday.get("haftalik_golge_guc_ok")),
        "haftalik_golge_birlesik_ok": bool(aday.get("haftalik_golge_birlesik_ok")),
        "haftalik_guc_bonus": float(aday.get("haftalik_guc_bonus", 0) or 0),
        "v12_ust_profil": aday.get("v12_ust_profil"),
        "v12_kurtarma": bool(aday.get("v12_kurtarma")),
        "v12_kurtarma_ilk_fiyat": float(aday.get("v12_kurtarma_ilk_fiyat", 0) or 0),
        "v12_kurtarma_5dk_getiri": float(aday.get("v12_kurtarma_5dk_getiri", 0) or 0),
        "teyit_deneyi": "V32_5_10dk_golge",
        "teyit_t0": {
            "fiyat": giris,
            "d3": float((aday.get("mikro") or {}).get("d3", 0) or 0),
            "d5": float((aday.get("mikro") or {}).get("d5", 0) or 0),
            "hacim": float(aday.get("hacim", 0) or 0),
            "teknik_havuzda": True,
        },
    }
    AL_OGRENME_KAYITLARI.append(kayit)
    _al_ogrenme_kaydet()
    paper_safe(paper_signal, kayit)


def aktif_al_takibi_var_mi(symbol):
    """Aynı coin için açık canlı/rapor kaydı varsa yinelenen adayı engeller."""
    if not symbol:
        return False
    for k in reversed(AL_OGRENME_KAYITLARI[-500:]):
        if (
            k.get("symbol") == symbol
            and (not k.get("tamamlandi") or (k.get("kayit_tipi") == "telegram" and 0 <= time.time() - float(k.get("zaman", 0) or 0) <= AL_BILDIR_SURESI))
            and str(k.get("kayit_tipi", "telegram")) in {
                "telegram", S49_RAPOR_KAYIT_TIPI
            }
        ):
            return True
    return False


def _v12_kurtarma_yukle():
    try:
        if os.path.exists(V12_KURTARMA_DOSYA):
            with open(V12_KURTARMA_DOSYA, "r", encoding="utf-8") as f:
                veri = json.load(f)
                if isinstance(veri, list):
                    return veri
    except Exception as e:
        print("V12 kurtarma kuyruğu okunamadı:", e)
    return []


def _v12_kurtarma_kaydet():
    try:
        klasor = os.path.dirname(os.path.abspath(V12_KURTARMA_DOSYA))
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        with open(V12_KURTARMA_DOSYA, "w", encoding="utf-8") as f:
            json.dump(V12_KURTARMA_BEKLEYEN[-1000:], f, ensure_ascii=False)
    except Exception as e:
        print("V12 kurtarma kuyruğu yazılamadı:", e)


def v12_ust_profil(kalite, getiri, d3, d5):
    return (d3 is not None and d5 is not None and kalite >= 70
            and getiri >= 0.50 and d3 >= 0.15 and d5 >= 0.50)


def v12_kurtarma_guncelle(
    adaylar, fiyatlar, btc_d, piyasa_fiyatlari, piyasa_medyan3, btc_giris, simdi=None
):
    """V12-only adayların 5dk filtresini ölçer; onaylananları canlı bildirir.

    Teyidi geçenler ve reddedilenler aynı 5dk fiyatından üç saat izlenir. Böylece
    filtrenin kazananı koruma ve yanlış sinyali eleme etkisi karşılaştırılabilir.
    Parametre uyumluluğu için piyasa alanları alınır; canlı AL kaydı açılmaz.
    """
    simdi = float(simdi if simdi is not None else time.time())
    aday_haritasi = {
        str(a.get("symbol", "")): a for a in (adaylar or []) if a.get("symbol")
    }
    degisti = False

    # Teyit anında geçen ve reddedilen bütün geçerli adayları aynı fiyat
    # başlangıcından üç saat izle. Telegram ve AL öğrenme listesine dokunma.
    for kayit in V12_KURTARMA_BEKLEYEN:
        if str(kayit.get("olcum_durumu", "")) != "izleniyor":
            continue
        symbol = str(kayit.get("symbol", ""))
        fiyat = float((fiyatlar or {}).get(symbol, 0) or 0)
        teyit_fiyati = float(kayit.get("teyit_fiyati", 0) or 0)
        if fiyat > 0 and teyit_fiyati > 0:
            getiri = _pct(fiyat, teyit_fiyati)
            kayit["max_getiri"] = round(
                max(float(kayit.get("max_getiri", 0) or 0), getiri), 3
            )
            kayit["min_getiri"] = round(
                min(float(kayit.get("min_getiri", 0) or 0), getiri), 3
            )
            kayit["son_getiri"] = round(getiri, 3)
            degisti = True
        teyit_zamani = float(kayit.get("teyit_zamani", simdi) or simdi)
        if simdi - teyit_zamani >= V12_KURTARMA_GOLGE_IZLEME:
            kayit["olcum_durumu"] = "tamamlandi"
            kayit["tamamlanma_zamani"] = simdi
            degisti = True

    # Önce daha önce kuyruğa alınmış adayların 5 dakika sonucunu değerlendir.
    for kayit in V12_KURTARMA_BEKLEYEN:
        if str(kayit.get("durum", "")) != "bekliyor":
            continue
        symbol = str(kayit.get("symbol", ""))
        gecen = simdi - float(kayit.get("zaman", simdi) or simdi)
        if gecen < V12_KURTARMA_BEKLEME:
            continue
        if gecen > V12_KURTARMA_BEKLEME + V12_KURTARMA_GECIKME_TOLERANSI:
            kayit.update({
                "durum": "suresi_gecti",
                "sonuc_zamani": simdi,
                "neden": "5dk teyit penceresi kaçtı",
            })
            degisti = True
            continue

        aday = aday_haritasi.get(symbol)
        guncel_fiyat = float((fiyatlar or {}).get(symbol, 0) or 0)
        ilk_fiyat = float(kayit.get("ilk_fiyat", 0) or 0)
        if guncel_fiyat <= 0 or ilk_fiyat <= 0:
            kayit.update({
                "durum": "gecersiz_olcum", "sonuc_zamani": simdi,
                "neden": "5dk fiyat verisi yok",
            })
            degisti = True
            continue

        ortak = [k for k in hedef_gruplari(simdi).get(symbol, []) if k.get("mesaj_kapisi") == "s49_ust_duzey"]
        if not ortak and ((aday is not None and aday.get("karar") == "🟢 AL") or aktif_al_takibi_var_mi(symbol)):
            kayit.update(durum="s49_normal_al", sonuc_zamani=simdi, neden="aktif AL veya normal kapı")
            degisti = True
            continue

        mikro = (aday or {}).get("mikro") or {}
        d3 = float(mikro.get("d3", 0) or 0) if aday is not None else None
        d5 = float(mikro.get("d5", 0) or 0) if aday is not None else None
        getiri = _pct(guncel_fiyat, ilk_fiyat)
        risk_uygun = bool(
            aday is not None and "Yüksek" not in str(aday.get("risk", "") or "")
        )
        kosullar = {
            "teknik_havuzda": aday is not None,
            "v12_hala_onayli": bool((aday or {}).get("golge_v12_al")),
            "fiyat_korundu": V12_KURTARMA_MIN_GETIRI <= getiri <= V12_KURTARMA_MAX_GETIRI,
            "d3_pozitif": d3 is not None and d3 >= 0,
            "d5_pozitif": d5 is not None and d5 >= 0,
            "risk_uygun": risk_uygun,
        }
        eksikler = [ad for ad, uygun in kosullar.items() if not uygun]
        kayit.update({
            "sonuc_zamani": simdi,
            "teyit_fiyati": guncel_fiyat,
            "5dk_getiri": round(getiri, 3),
            "d3": round(d3, 3) if d3 is not None else None,
            "d5": round(d5, 3) if d5 is not None else None,
            "risk": str((aday or {}).get("risk", "")),
            "kosullar": kosullar,
            "teyit_zamani": simdi,
            "max_getiri": 0.0,
            "min_getiri": 0.0,
            "son_getiri": 0.0,
            "olcum_durumu": "izleniyor",
        })
        if eksikler:
            kayit["durum"] = "reddedildi"
            kayit["neden"] = ", ".join(eksikler)
            print(f"[V12 KURTARMA GÖLGE RED] {symbol} | {kayit['neden']}")
            degisti = True
            continue

        kalite = float((aday or {}).get("kod_oneri_kalite", 0) or 0)
        ust = v12_ust_profil(kalite, getiri, d3, d5)
        kayit["v12_ust_profil"] = ust
        kayit["durum"] = "golge_onaylandi"
        kayit["neden"] = "5dk fiyat/havuz/momentum/risk teyidi geçti"
        al_karar_izi(
            symbol, "v12_kurtarma_golge", "ONAYLANDI",
            getiri=getiri, d3=d3, d5=d5
        )
        print(f"[V12 KURTARMA ONAY] {symbol} | 5dk={getiri:+.2f}%")
        # V54: aynı teyit koşulları; giriş fiyatı 5dk anındaki ticker.
        if ortak:
            kayit["ortak_onay"] = True
            if not S49_RAPOR_MODU and not any(k.get("mesaj_kapisi") == "v12_kurtarma" for k in hedef_gruplari(simdi).get(symbol, [])):
                canli = dict(aday, fiyat=guncel_fiyat, mesaj_kapisi="v12_kurtarma", v12_kurtarma=True)
                if telegram_gonder(f"🛟 V12 teyidi de alındı — {symbol.removesuffix('TRY')}\nTeyit fiyatı: {guncel_fiyat:.8g}"):
                    canli["_sinyal_event_id"] = _sinyal_sira_ekle(symbol, guncel_fiyat)
                    al_ogrenme_baslat(canli, btc_d, piyasa_fiyatlari, piyasa_medyan3, btc_giris)
                    kayit["telegram_gonderildi"] = True
        elif not S49_RAPOR_MODU and not aktif_al_takibi_var_mi(symbol):
            canli = dict(aday)
            canli.update(fiyat=guncel_fiyat, mesaj_kapisi="v12_kurtarma",
                         v12_kurtarma=True, v12_kurtarma_ilk_fiyat=ilk_fiyat,
                         v12_kurtarma_5dk_getiri=getiri, s49_guclu_devam=False)
            canli["v12_ust_profil"] = ust
            baslik = "🏆 V12 ÜST DÜZEY TEYİTLİ FIRSAT" if ust else "🛟 V12 TEYİTLİ FIRSAT"
            metin = (f"{baslik} — {symbol.removesuffix('TRY')}\n"
                     f"💰 Fiyat: {guncel_fiyat:.8g} TL\n"
                     f"Kod Kalitesi: {float(canli.get('kod_oneri_kalite', 0) or 0):.1f}\n"
                     f"5dk teyit: %{getiri:+.2f} | Neden: 6/6\n"
                     f"3dk: %{d3:+.2f} | 5dk: %{d5:+.2f}\n"
                     "V12 onayı • Fiyat korundu • Momentum pozitif • Risk uygun\n" + asama_satir(canli))
            if telegram_gonder(metin):
                giris_takibe_al(canli)
                canli["_sinyal_event_id"] = _sinyal_sira_ekle(symbol, guncel_fiyat)
                al_ogrenme_baslat(canli, btc_d, piyasa_fiyatlari, piyasa_medyan3, btc_giris)
                kesif_telegram_isaretle(canli)
                uzun_kesif_telegram_isaretle(canli)
                kayit["telegram_gonderildi"] = True
            else:
                kayit["telegram_gonderildi"] = False
        degisti = True

    # Ardından bu taramada ilk kez görülen V12-only adaylarını kuyruğa al.
    for aday in (adaylar or []):
        symbol = str(aday.get("symbol", ""))
        if not symbol or not aday.get("golge_v12_al"):
            continue
        if not any(k.get("mesaj_kapisi") == "s49_ust_duzey" for k in hedef_gruplari(simdi).get(symbol, [])) and (aday.get("karar") == "🟢 AL" or aktif_al_takibi_var_mi(symbol)):
            continue
        yakin_kayit = any(
            k.get("symbol") == symbol
            and simdi - float(k.get("zaman", 0) or 0) < V12_KURTARMA_YENIDEN_ADAY_SURESI
            for k in reversed(V12_KURTARMA_BEKLEYEN[-300:])
        )
        if yakin_kayit:
            continue
        ilk_fiyat = float(aday.get("fiyat", 0) or 0)
        if ilk_fiyat <= 0:
            continue
        mikro = aday.get("mikro") or {}
        V12_KURTARMA_BEKLEYEN.append({
            "symbol": symbol,
            "zaman": simdi,
            "ilk_fiyat": ilk_fiyat,
            "durum": "bekliyor",
            "ilk_d3": float(mikro.get("d3", 0) or 0),
            "ilk_d5": float(mikro.get("d5", 0) or 0),
            "ilk_risk": str(aday.get("risk", "")),
            "ilk_v12_neden": str(aday.get("golge_v12_neden", "")),
            "ilk_s49_karar": str(aday.get("karar", "")),
            "kod_surumu": "V56",
        })
        print(f"[V12 KURTARMA KUYRUK] {symbol} | fiyat={ilk_fiyat:.4f}")
        degisti = True

    if degisti:
        _v12_kurtarma_kaydet()


def s49_akis_olc(aday):
    """Public market data; incomplete windows never count as zero volume."""
    import math
    def num(x):
        v=float(x)
        if not math.isfinite(v): raise ValueError('nonfinite')
        return v
    out={}
    try:
        sym=aday['symbol']
        r=requests.get('https://api.btcturk.com/api/v2/orderbook',params={'pairSymbol':sym,'limit':10},timeout=3)
        r.raise_for_status(); b=r.json()['data']
        bids=sorted([(num(x[0]),num(x[1])) for x in b['bids'] if num(x[0])>0 and num(x[1])>0],reverse=True)
        asks=sorted([(num(x[0]),num(x[1])) for x in b['asks'] if num(x[0])>0 and num(x[1])>0])
        bid,ask=bids[0][0],asks[0][0]
        if ask<bid: raise ValueError('crossed book')
        out.update(derinlik=sum(p*q for p,q in bids)/sum(p*q for p,q in asks),spread=100*(ask/bid-1),ilk_kademe=bids[0][1]/asks[0][1])
        r=requests.get('https://api.btcturk.com/api/v2/trades',params={'pairSymbol':sym,'last':50},timeout=3)
        r.raise_for_status(); now=time.time(); rows=[]; seen=set()
        for x in r.json()['data']:
            t=num(x['date']); t=t/1000 if t>1e11 else t
            p,q=num(x['price']),num(x['amount'])
            ident=x.get('id',x.get('tradeId'))
            if ident is not None:
                if ident in seen: continue
                seen.add(ident)
            if p>0 and q>0 and t<=now+2: rows.append((t,p,q))
        rows.sort()
        if not rows or now-rows[-1][0]>10: return out
        prev=None; direction=0; trades=[]
        for t,p,q in rows:
            if prev is not None and p!=prev: direction=1 if p>prev else -1
            trades.append((t,p,p*q,direction)); prev=p
        for w in (10,20,60):
            if rows[0][0]>now-w: continue
            a=[x for x in trades if now-w<=x[0]<=now]
            if not a: continue
            total=sum(x[2] for x in a); buy=sum(x[2] for x in a if x[3]>0); sell=sum(x[2] for x in a if x[3]<0)
            out[str(w)]={'tl':total,'net_tahmin':buy-sell,'alici_tahmin':buy/total,'yon_kapsama':(buy+sell)/total,'adet':len(a)}
        a=[x for x in trades if now-20<=x[0]<=now]
        if '20' in out and a:
            out['koruma']=100*(a[-1][1]/max(x[1] for x in a)-1)
            out['iki_dilim']=all(sum(x[2]*x[3] for x in a if lo<=x[0]<hi)>0 for lo,hi in ((now-20,now-10),(now-10,now+0.001)))
            out['fiyat_farki']=100*(a[-1][1]/float(aday['fiyat'])-1)
    except Exception as e:
        print('[S49 AKIS]',aday.get('symbol'),type(e).__name__)
    return out


def s49_akis_teyit(m):
    a=m.get('20') or {}
    return bool(a.get('adet',0)>=5 and a.get('yon_kapsama',0)>=.8 and a.get('alici_tahmin',0)>=.65 and a.get('net_tahmin',0)>0 and m.get('iki_dilim') and m.get('koruma',-999)>=-.30 and abs(m.get('fiyat_farki',999))<=.30 and 0<=m.get('spread',999)<=.30 and m.get('derinlik',0)>=1.2)


def s49_seviye_belirle(a, akis_ok):
    # Upper tier always requires current flow confirmation.
    return 1 if akis_ok and (s49_ust_profil(a) or a.get('s49_buyuk_yeni') or (float(a.get('kod_oneri_kalite',0) or 0)>=76 and float(a.get('devam_gucu',0) or 0)>=80)) else 2


def s49_akis_bekle(m):
    # Experimental conservative veto: three simultaneous negative signs.
    a=m.get('20') or {}
    return bool(a.get('adet',0)>=5 and a.get('yon_kapsama',0)>=.8
                and a.get('tl',0)>0 and a.get('net_tahmin',0)<=-.15*a['tl']
                and 0<m.get('derinlik',0)<=.8 and m.get('iki_dilim') is False)


def s49_seviye_baslik(seviye):
    return "💎💎 S49 ÜST DÜZEY FIRSAT" if seviye == 1 else "💎 S49 GÜÇLÜ FIRSAT"


def s49_akis_satir(m):
    a=m.get('20')
    if not a: return '💵 20sn işlem hacmi: veri kapsamı yetersiz\n'
    return (f"💵 20sn işlem: {a['tl']:,.0f} TL | Tahmini net alış: {a['net_tahmin']:+,.0f} TL\n"
            f"📚 Derinlik: {m.get('derinlik',0):.2f}x | Alış sürekliliği: {'var' if m.get('iki_dilim') else 'teyitsiz'}\n")


def s49_buyuk_hareket_adayi(aday):
    """Deneysel TRUMP tipi profil; yalnız mevcut canlı mesajı vurgular."""
    mikro = aday.get("mikro") or {}
    teknik = aday.get("teknik") or {}
    d3 = float(mikro.get("d3", 0) or 0)
    d5 = float(mikro.get("d5", 0) or 0)
    return (aday.get("mesaj_kapisi") == "s49_ust_duzey"
            and float(aday.get("kod_oneri_kalite", 0) or 0) >= 90
            and float(aday.get("ai_skoru", 0) or 0) >= 95
            and float(aday.get("devam_gucu", 0) or 0) >= 80
            and int(aday.get("neden_ana_sayi", 0) or 0) >= 4
            and bool(aday.get("basamakli_trend") and aday.get("btc_farki_aciliyor")
                     and aday.get("momentum_hizlaniyor"))
            and bool(aday.get("kod_oneri_d3_ok") and aday.get("kod_oneri_d5_ok"))
            and 30 <= float(teknik.get("adx", 0) or 0) <= 48.01
            and d3 >= 0.31 and d5 >= 0.80 and d3 <= d5)


def s49_ust_profil(aday):
    mikro = aday.get("mikro") or {}
    return (aday.get("mesaj_kapisi") == "s49_ust_duzey"
            and float(aday.get("kod_oneri_kalite", 0) or 0) >= 100
            and float(aday.get("ai_skoru", 0) or 0) >= 100
            and float(aday.get("devam_gucu", 0) or 0) >= 80
            and bool(aday.get("kod_oneri_d3_ok") and aday.get("kod_oneri_d5_ok"))
            and float(mikro.get("d3", 0) or 0) >= 0.90
            and float(mikro.get("d5", 0) or 0) >= 0.90)


def mesaj_kapisi_etiketi(mesaj_kapisi):
    """Sonuç mesajında ilk AL'ın hangi Telegram yolundan geldiğini gösterir."""
    return {
        "guclu_erken": "🚨 GÜÇLÜ ERKEN UYARI",
        "mikro_erken": "🌱 MİKRO ERKEN UYARI",
        "v_donus": "✅ V DÖNÜŞ TEYİTLİ",
        "secili_al": "🟢 SEÇİLİ AL",
        "s49_ust_duzey": "💎 S49 GÜÇLÜ TREND FIRSATI",
        "s49_firsat": "⚡ S49 FIRSAT",
        "dusen_piyasa_firsati": "🔻 DÜŞEN PİYASA FIRSATI",
        "v12_kurtarma": "🛟 V12 TEYİTLİ FIRSAT",
        "ath": "🔥 ATH BENZERİ",
    }.get(str(mesaj_kapisi or ""), "S49 AL")


def hedef_gruplari(simdi):
    gruplar = {}
    for k in sorted(AL_OGRENME_KAYITLARI, key=lambda x: float(x.get("zaman", 0) or 0)):
        if k.get("kayit_tipi") != "telegram" or k.get("hedef_plani") != "s49_3_5_7":
            continue
        if not k.get("symbol") or float(k.get("giris", 0) or 0) <= 0:
            continue
        if not 0 <= simdi - float(k.get("zaman", 0) or 0) <= AL_BILDIR_SURESI:
            continue
        gruplar.setdefault(k["symbol"], []).append(k)
    return gruplar


def hedef_ortak_bildir(fiyatlar, simdi):
    degisti = False
    for symbol, grup in hedef_gruplari(simdi).items():
        fiyat = fiyatlar.get(symbol)
        if not fiyat:
            continue
        bildirilen = {h for k in grup for h in (k.get("bildirilen_hedefler") or [])}
        getiriler = [(k, _pct(fiyat, float(k["giris"]))) for k in grup]
        for hedef in AL_BILDIR_HEDEFLER:
            if hedef in bildirilen or max(g for k, g in getiriler) < hedef:
                continue
            satir = [f"🎯 +%{hedef:.0f} HEDEF GÖRÜLDÜ — {symbol.removesuffix('TRY')}", f"Güncel: {fiyat:.4f}"]
            for k, g in getiriler:
                etiket = mesaj_kapisi_etiketi(k.get("mesaj_kapisi"))
                if k.get("mesaj_kapisi") == "v12_kurtarma" and k.get("v12_ust_profil"):
                    etiket = "🏆 V12 ÜST DÜZEY TEYİTLİ FIRSAT"
                if k.get("s49_profil") in {"ust", "elit"}:
                    etiket = "💎💎 S49 ÜST DÜZEY FIRSAT" if k["s49_profil"] == "ust" else "💎 S49 ELİT FIRSAT"
                if k.get("s49_seviye") in (1, 2):
                    etiket = s49_seviye_baslik(k["s49_seviye"])
                satir.append(f"{etiket}: {float(k['giris']):.4f} | %{g:+.2f}")
            if telegram_gonder("\n".join(satir)):
                bildirilen.add(hedef)
                degisti = True
        for k, g in getiriler:
            if g >= 5 and not k.get("tamamlandi"):
                _sinyal_sira_hit5_isaretle(symbol, k.get("sinyal_event_id"))
            if set(k.get("bildirilen_hedefler") or []) != bildirilen:
                k["bildirilen_hedefler"] = sorted(bildirilen)
                degisti = True
            k["kar_mesaji_gonderildi"] = 5.0 in bildirilen
    return degisti


def al_ogrenme_guncelle(ticker):
    _qtick(ticker)
    paper_safe(paper_tick, ticker)
    if not AL_OGRENME_KAYITLARI:
        return

    simdi = time.time()
    fiyatlar = {}
    for coin in ticker:
        try:
            sym = coin.get("pair", "")
            f = float(coin.get("last", 0) or 0)
            if sym and f > 0:
                fiyatlar[sym] = f
        except Exception:
            pass

    degisti = hedef_ortak_bildir(fiyatlar, simdi) if not S49_RAPOR_MODU else False
    for k in AL_OGRENME_KAYITLARI:
        symbol = k.get("symbol")
        fiyat = fiyatlar.get(symbol)
        giris = float(k.get("giris", 0) or 0)
        if k.get('s49_seviye') in (1,2) and fiyat and giris>0 and 0<=simdi-float(k.get('zaman',0))<=AL_BILDIR_SURESI:
            g=_pct(fiyat,giris)
            m=k.setdefault('s49_uzun_akis_sonuc',{'tepe':0.,'dip':0.,'son_zaman':0})
            m['tepe']=max(m['tepe'],g); m['dip']=min(m['dip'],g); m['son_zaman']=simdi
            for h in (5,10,20,30):
                if g>=h and m['dip']>-2.5: m.setdefault('temiz_'+str(h),True)
            degisti=True
        if k.get("tamamlandi"):
            continue
        if fiyat and giris > 0:
            getiri = _pct(fiyat, giris)
            k["max_getiri"] = round(max(float(k.get("max_getiri", 0) or 0), getiri), 3)
            k["min_getiri"] = round(min(float(k.get("min_getiri", 0) or 0), getiri), 3)
            gecen_sn = max(0, int(simdi - float(k.get("zaman", simdi))))
            for hedef in (2, 3, 4, 5, 7, 20):
                alan = f"hedef{hedef}_sure_sn"
                if getiri >= hedef and k.get(alan) is None:
                    k[alan] = gecen_sn

            # V27: Gecikmeli teyit verilseydi, teyit fiyatından sonraki gerçek
            # tepe/dip ne olurdu? 15 saniyelik mevcut fiyat takibiyle ayrıca ölç.
            for teyit_alan in ("teyit_5dk", "teyit_10dk"):
                snap = k.get(teyit_alan)
                if not isinstance(snap, dict) or not snap.get("uygun_olcum"):
                    continue
                teyit_fiyati = float(snap.get("fiyat", 0) or 0)
                if teyit_fiyati <= 0:
                    continue
                teyit_getiri = _pct(fiyat, teyit_fiyati)
                snap["max_getiri"] = round(
                    max(float(snap.get("max_getiri", 0) or 0), teyit_getiri), 3
                )
                snap["min_getiri"] = round(
                    min(float(snap.get("min_getiri", 0) or 0), teyit_getiri), 3
                )
            degisti = True


        if simdi - float(k.get("zaman", simdi)) < AL_OGRENME_SURESI:
            continue

        if fiyat and giris > 0:
            k["son_getiri"] = round(_pct(fiyat, giris), 3)

        piyasa_getirileri = []
        for sym, ilk in (k.get("piyasa_giris_fiyatlari") or {}).items():
            son = fiyatlar.get(sym)
            try:
                ilk = float(ilk)
                if ilk > 0 and son:
                    piyasa_getirileri.append(_pct(son, ilk))
            except Exception:
                pass
        piyasa_3s = statistics.median(piyasa_getirileri) if piyasa_getirileri else 0.0
        k["piyasa_3s_getiri"] = round(piyasa_3s, 3)

        btc_giris = float(k.get("btc_giris", 0) or 0)
        btc_son = float(fiyatlar.get("BTCTRY", 0) or 0)
        k["btc_3s_son_getiri"] = round(_pct(btc_son, btc_giris), 3) if btc_giris > 0 and btc_son > 0 else None

        if k.get("son_getiri") is not None:
            k["piyasa_ustu"] = round(float(k["son_getiri"]) - piyasa_3s, 3)
        k["tamamlandi"] = True
        k["tamamlanma_zamani"] = simdi
        degisti = True

    if degisti:
        _al_ogrenme_kaydet()


def iki_asamali_teyit_guncelle(adaylar, fiyatlar, simdi=None):
    """V27 gerçek AL'ları 5/10 dk sonra gölgede yeniden değerlendirir.

    Canlı karar veya Telegram üretmez. Bir teyit penceresi bot kapalıyken
    kaçırıldıysa geç bir anı 5/10 dakika diye etiketlemek yerine ölçümü geçersiz
    sayar. Hacim yalnız kaydedilir; sert teyit koşulu değildir.
    """
    if not AL_OGRENME_KAYITLARI:
        return
    simdi = float(simdi if simdi is not None else time.time())
    aday_haritasi = {
        str(a.get("symbol", "")): a for a in (adaylar or []) if a.get("symbol")
    }
    asamalar = (
        ("teyit_5dk", TEYIT_5DK_SANIYE, TEYIT_5DK_FIYAT_TABANI),
        ("teyit_10dk", TEYIT_10DK_SANIYE, TEYIT_10DK_FIYAT_TABANI),
    )
    degisti = False

    for k in AL_OGRENME_KAYITLARI:
        if k.get("tamamlandi") or str(k.get("kod_surumu", "")) not in {"V31", "V32", "V54", "V55", "V56"}:
            continue
        baslangic = float(k.get("zaman", 0) or 0)
        gecen = simdi - baslangic
        symbol = str(k.get("symbol", ""))
        giris = float(k.get("giris", 0) or 0)

        for alan, hedef_sn, fiyat_tabani in asamalar:
            if alan in k or gecen < hedef_sn:
                continue
            if gecen > hedef_sn + TEYIT_OLCUM_GECIKME_TOLERANSI:
                k[alan] = {
                    "uygun_olcum": False,
                    "neden": "ölçüm penceresi kaçtı",
                    "olcum_gecikme_sn": int(gecen - hedef_sn),
                }
                degisti = True
                continue

            fiyat = float((fiyatlar or {}).get(symbol, 0) or 0)
            if giris <= 0 or fiyat <= 0:
                continue
            aday = aday_haritasi.get(symbol)
            mikro = (aday or {}).get("mikro") or {}
            havuzda = aday is not None
            d3 = float(mikro.get("d3", 0) or 0) if havuzda else None
            d5 = float(mikro.get("d5", 0) or 0) if havuzda else None
            hacim = float((aday or {}).get("hacim", 0) or 0) if havuzda else None
            fiyat_getirisi = _pct(fiyat, giris)
            fiyat_korundu = fiyat_getirisi >= fiyat_tabani
            momentum_korundu = bool(
                havuzda and d3 is not None and d5 is not None and d3 >= 0 and d5 >= 0
            )
            t0_hacim = float((k.get("teyit_t0") or {}).get("hacim", 0) or 0)

            k[alan] = {
                "uygun_olcum": True,
                "zaman": simdi,
                "gecen_sn": int(gecen),
                "fiyat": fiyat,
                "ilk_fiyata_getiri": round(fiyat_getirisi, 3),
                "fiyat_tabani": fiyat_tabani,
                "fiyat_korundu": bool(fiyat_korundu),
                "teknik_havuzda": bool(havuzda),
                "momentum_korundu": bool(momentum_korundu),
                "tam_teyit": bool(fiyat_korundu and havuzda and momentum_korundu),
                "d3": round(d3, 3) if d3 is not None else None,
                "d5": round(d5, 3) if d5 is not None else None,
                "hacim": round(hacim, 3) if hacim is not None else None,
                "hacim_t0_orani": (
                    round(hacim / t0_hacim, 3)
                    if hacim is not None and t0_hacim > 0 else None
                ),
                "max_getiri": 0.0,
                "min_getiri": 0.0,
            }
            print(
                f"[V32 GÖLGE TEYİT] {symbol} | {alan} | "
                f"fiyat={fiyat_getirisi:+.2f}% | havuz={havuzda} | "
                f"momentum={momentum_korundu} | tam={k[alan]['tam_teyit']}"
            )
            degisti = True

    if degisti:
        _al_ogrenme_kaydet()


def iki_asamali_teyit_raporu(tamam):
    """V27 gölge teyitlerinin gerçek sonuç karşılaştırmasını üretir."""
    v27 = [
        x for x in tamam
        if str(x.get("kod_surumu", "")) in {"V31", "V32", "V54", "V55", "V56"}
        and str(x.get("teyit_deneyi", "")) in {"V31_5_10dk_golge", "V32_5_10dk_golge"}
    ]
    satirlar = ["⏱️ V32 5/10 DK GÖLGE TEYİT DENEYİ"]
    herhangi = False

    for alan, etiket in (("teyit_5dk", "5dk"), ("teyit_10dk", "10dk")):
        uygun = [
            x for x in v27
            if isinstance(x.get(alan), dict) and x[alan].get("uygun_olcum")
        ]
        if not uygun:
            satirlar.append(f"• {etiket}: henüz zamanında tamamlanmış ölçüm yok")
            continue
        herhangi = True
        ilk_kazanan = [x for x in uygun if float(x.get("max_getiri", 0) or 0) >= 5.0]
        ilk_yanlis = [
            x for x in uygun
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        ]

        for kosul, ad in (("fiyat_korundu", "fiyat koruma"), ("tam_teyit", "tam teyit")):
            kabul = [x for x in uygun if bool(x[alan].get(kosul))]
            gec_kazanan = [
                x for x in kabul if float(x[alan].get("max_getiri", 0) or 0) >= 5.0
            ]
            gec_yanlis = [
                x for x in kabul
                if float(x[alan].get("max_getiri", 0) or 0) < 5.0
                and float(x[alan].get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
            ]
            kaz_korunan = sum(1 for x in ilk_kazanan if bool(x[alan].get(kosul)))
            yanlis_elenen = sum(1 for x in ilk_yanlis if not bool(x[alan].get(kosul)))
            basari = len(gec_kazanan) / len(kabul) * 100.0 if kabul else 0.0
            yanlis_oran = len(gec_yanlis) / len(kabul) * 100.0 if kabul else 0.0
            kaz_koruma = kaz_korunan / len(ilk_kazanan) * 100.0 if ilk_kazanan else 0.0
            yanlis_eleme = yanlis_elenen / len(ilk_yanlis) * 100.0 if ilk_yanlis else 0.0
            satirlar.append(
                f"• {etiket} {ad}: kabul {len(kabul)}/{len(uygun)} | "
                f"teyit sonrası +%5 %{basari:.1f} | yanlış %{yanlis_oran:.1f} | "
                f"ilk kazananı koruma %{kaz_koruma:.1f} | ilk yanlışı eleme %{yanlis_eleme:.1f}"
            )

        # Kötü piyasa etkisini karıştırmamak için tam teyidi giriş rejimine göre ayır.
        for rejim in ("Güçlü", "Yatay", "Zayıf"):
            grup = [x for x in uygun if str(x.get("piyasa_rejim", "")) == rejim]
            kabul = [x for x in grup if bool(x[alan].get("tam_teyit"))]
            if len(grup) < 3:
                continue
            kaz = sum(
                1 for x in kabul if float(x[alan].get("max_getiri", 0) or 0) >= 5.0
            )
            satirlar.append(
                f"  ↳ {etiket} {rejim}: tam teyit {len(kabul)}/{len(grup)} | "
                f"teyit sonrası +%5 %{(kaz / len(kabul) * 100.0) if kabul else 0.0:.1f}"
            )

    if not herhangi:
        satirlar.append("• Sonuç için yeni V32 AL'larının 5/10 dk ve 3 saat takibini tamamlaması gerekiyor.")
    satirlar.append("• Bu deney mevcut AL mesajını bekletmez veya elemez; yalnız karşılaştırır.")
    return "\n".join(satirlar)


def dusen_piyasa_firsati_raporu(kayitlar):
    """Düşen piyasa gölge adaylarını normal V31 başarısına karıştırmadan ölçer."""
    tamam = [
        x for x in kayitlar
        if x.get("tamamlandi")
        and str(x.get("mesaj_kapisi", "")) == "dusen_piyasa_firsati_golge"
    ]
    acik = [
        x for x in kayitlar
        if not x.get("tamamlandi")
        and str(x.get("mesaj_kapisi", "")) == "dusen_piyasa_firsati_golge"
    ]
    sat = ["🔻 DÜŞEN PİYASA FIRSATI — GÖLGE BAŞARI TESTİ"]
    if not tamam:
        sat.append(f"• Tamamlanan gölge adayı yok | bekleyen={len(acik)}")
        sat.append("• Telegram üretmez ve normal V31 başarı oranına dahil edilmez.")
        return "\n".join(sat)

    n = len(tamam)
    def hedef_orani(hedef):
        return sum(1 for x in tamam if float(x.get("max_getiri", 0) or 0) >= hedef) / n * 100.0

    yanlis = sum(
        1 for x in tamam
        if float(x.get("max_getiri", 0) or 0) < 2.0
        and float(x.get("min_getiri", 0) or 0) <= DUSEN_PIYASA_YANLIS_ESIK
    )
    tepeler = [float(x.get("max_getiri", 0) or 0) for x in tamam]
    dipler = [float(x.get("min_getiri", 0) or 0) for x in tamam]
    sure2 = [float(x.get("hedef2_sure_sn")) / 60.0 for x in tamam if x.get("hedef2_sure_sn") is not None]
    sure3 = [float(x.get("hedef3_sure_sn")) / 60.0 for x in tamam if x.get("hedef3_sure_sn") is not None]
    sat.extend([
        f"• Tamamlanan={n} | bekleyen={len(acik)}",
        f"• +%2 %{hedef_orani(2):.1f} | +%3 %{hedef_orani(3):.1f} | +%5 %{hedef_orani(5):.1f}",
        f"• Yanlış tepki (-%{abs(DUSEN_PIYASA_YANLIS_ESIK):.1f}, +%2 görmeden): %{yanlis / n * 100.0:.1f}",
        f"• Zirve medyan %{statistics.median(tepeler):+.2f} | dip medyan %{statistics.median(dipler):+.2f}",
        f"• +%2 medyan süre: {statistics.median(sure2):.0f}dk" if sure2 else "• +%2 medyan süre: hedef gören yok",
        f"• +%3 medyan süre: {statistics.median(sure3):.0f}dk" if sure3 else "• +%3 medyan süre: hedef gören yok",
        "• Telegram üretmez; normal V31 başarı oranına dahil edilmeden zayıf piyasa kısa tepkisini ölçer.",
    ])
    return "\n".join(sat)


def yuzde5_basariraporu_gerekirse_gonder():
    """Her 3 günde bir saat 08:00 TR'de +%5 yakalama raporunu gönderir."""
    global _YUZDE5_META

    simdi = time.time()
    gonder, planli_ts = _s49_planli_rapor_zamani(simdi, _YUZDE5_META)
    if not gonder:
        return

    pencere_bas = planli_ts - YUZDE5_RAPOR_ARALIGI
    pencere_son = planli_ts

    # Yalnız bu 3 günlük rapor penceresinde açılan AL kayıtları.
    tum = [
        x for x in AL_OGRENME_KAYITLARI
        if pencere_bas <= float(x.get("zaman", 0) or 0) < pencere_son
    ]

    dusen_piyasa_metni = dusen_piyasa_firsati_raporu(tum)
    # Rapor modunda gerçek Telegram yerine, mesaj koşulunu geçen fakat
    # susturulan S49 adayları aynı giriş fiyatından üç saat ölçülür. Böylece
    # canlı mesaj kapansa da S49 başarı raporu veri üretmeye devam eder.
    # Mod geçişi üç günlük pencerenin ortasına denk gelebilir. Eski canlı,
    # rapor-modu ve yeni alt-yol gölge kayıtlarını birlikte koru.
    ana_kayit_tipleri = {
        "telegram", S49_RAPOR_KAYIT_TIPI, S49_ALT_YOL_GOLGE_KAYIT_TIPI,
    }

    # Düşen Piyasa Fırsatı farklı hedef/risk mantığıyla çalıştığı için ana
    # V32 +%5 hesabına karıştırılmaz; hemen alttaki ayrı bölümde ölçülür.
    normal_tum = [
        x for x in tum
        if str(x.get("kayit_tipi", "telegram")) in ana_kayit_tipleri
        and str(x.get("mesaj_kapisi", "")) not in {
            "dusen_piyasa_firsati", "dusen_piyasa_firsati_golge"
        }
    ]
    tamam = [x for x in normal_tum if x.get("tamamlandi")]
    acik = [x for x in normal_tum if not x.get("tamamlandi")]
    basarili = [
        x for x in tamam
        if float(x.get("max_getiri", 0) or 0) >= 5.0
    ]
    basarisiz = [
        x for x in tamam
        if float(x.get("max_getiri", 0) or 0) < 5.0
    ]
    yanlis = [
        x for x in basarisiz
        if float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
    ]
    notr = [x for x in basarisiz if x not in yanlis]

    oran = (len(basarili) / len(tamam) * 100.0) if tamam else 0.0
    ort_tepe = (
        sum(float(x.get("max_getiri", 0) or 0) for x in tamam) / len(tamam)
        if tamam else 0.0
    )
    ort_dip = (
        sum(float(x.get("min_getiri", 0) or 0) for x in tamam) / len(tamam)
        if tamam else 0.0
    )
    yanlis_oran = (len(yanlis) / len(tamam) * 100.0) if tamam else 0.0
    net_kalite = (
        len(basarili) / (len(basarili) + len(yanlis)) * 100.0
        if basarili or yanlis else 0.0
    )

    def _bayrak_orani(grup, alan):
        return sum(1 for x in grup if x.get(alan)) / len(grup) * 100.0 if grup else 0.0

    def _kosul_orani(grup, kosul):
        return sum(1 for x in grup if kosul(x)) / len(grup) * 100.0 if grup else 0.0

    def _al_cift_momentum(x):
        return bool(x.get("cift_momentum")) or (
            float(x.get("d3", 0) or 0) >= KOD_ONERI_D3_ESIK
            and float(x.get("d5", 0) or 0) >= KOD_ONERI_D5_ESIK
        )

    def _al_trend_cok_guclu(x):
        return bool(x.get("trend_cok_guclu")) or float(x.get("adx", 0) or 0) >= 30.0

    # Yalnız Telegram'a gerçekten gönderilmiş AL kayıtlarında, kazananları
    # koruyarak yanlış (-%2.5) sinyalleri eleme fırsatlarını ara.
    sayisal_alanlar = [
        ("Kod Kalitesi", "kod_kalite"),
        ("Kod Genel Güç", "kod_genel"),
        ("Momentum Bloğu", "kod_momentum_blok"),
        ("Momentum Kalitesi", "kod_momentum"),
        ("Devam", "devam"), ("Kalıcılık", "kalicilik"),
        ("Radar", "radar"), ("3dk momentum", "d3"),
        ("5dk momentum", "d5"), ("BTC farkı", "btc_fark3"),
        ("Coin-BTC 60dk", "coin_btc_60"),
        ("Coin-Piyasa 60dk", "coin_piyasa_60"),
        ("Lider", "lider"), ("Hacim", "hacim"),
        ("ADX", "adx"), ("RSI", "rsi"),
        ("Önemli neden", "neden_ana_sayi"),
    ]

    def _alan_degerleri(grup, alan):
        vals = []
        for x in grup:
            if alan not in x or x.get(alan) is None:
                continue
            try:
                vals.append(float(x.get(alan)))
            except (TypeError, ValueError):
                pass
        return vals

    ayrimlar = []
    for ad, alan in sayisal_alanlar:
        kaz = _alan_degerleri(basarili, alan)
        kay = _alan_degerleri(yanlis, alan)
        if len(kaz) < 3 or len(kay) < 3:
            continue
        kaz_ort = sum(kaz) / len(kaz)
        kay_ort = sum(kay) / len(kay)
        olcek = max(1.0, (abs(kaz_ort) + abs(kay_ort)) / 2.0)
        ayrimlar.append((abs(kaz_ort - kay_ort) / olcek, ad, alan, kaz_ort, kay_ort))
    ayrimlar.sort(reverse=True)

    eleme_adaylari = []
    rejim_sayisi = len({str(x.get("piyasa_rejim", "")) for x in tamam if x.get("piyasa_rejim")})
    if len(basarili) >= 8 and len(yanlis) >= 8 and rejim_sayisi >= 2:
        for ad, alan in sayisal_alanlar:
            kaz = _alan_degerleri(basarili, alan)
            kay = _alan_degerleri(yanlis, alan)
            if len(kaz) < 8 or len(kay) < 8:
                continue
            birlesik = sorted(kaz + kay)
            if not birlesik or birlesik[0] == birlesik[-1]:
                continue
            esikler = sorted({
                birlesik[min(len(birlesik) - 1, max(0, int((len(birlesik) - 1) * q)))]
                for q in (0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80)
            })
            for esik in esikler:
                for yon in ("üst", "alt"):
                    if yon == "üst":
                        kaz_kalan = sum(1 for v in kaz if v >= esik)
                        yanlis_kalan = sum(1 for v in kay if v >= esik)
                        isaret = "≥"
                    else:
                        kaz_kalan = sum(1 for v in kaz if v <= esik)
                        yanlis_kalan = sum(1 for v in kay if v <= esik)
                        isaret = "≤"
                    kaz_koruma = kaz_kalan / len(kaz) * 100.0
                    yanlis_eleme = (1.0 - yanlis_kalan / len(kay)) * 100.0
                    # Kazananları koruma önceliklidir. Küçük kazanım için çok
                    # kazanan kaybettiren eşikler öneri listesine giremez.
                    if kaz_koruma < 80.0 or yanlis_eleme < 20.0:
                        continue
                    puan = yanlis_eleme - 1.5 * (100.0 - kaz_koruma)
                    eleme_adaylari.append(
                        (puan, yanlis_eleme, kaz_koruma, ad, alan, isaret, esik)
                    )
        eleme_adaylari.sort(reverse=True)

    yanlis_analiz = ["🔬 +%5 YAPAN / YANLIŞ MESAJ ÖZELLİKLERİ"]
    if ayrimlar:
        for _, ad, _, kaz_ort, kay_ort in ayrimlar[:7]:
            yanlis_analiz.append(f"• {ad}: +%5 {kaz_ort:.2f} | yanlış {kay_ort:.2f}")
    else:
        yanlis_analiz.append("• Sayısal karşılaştırma için yeterli ortak alan yok.")

    yanlis_analiz.append("")
    yanlis_analiz.append("🛡️ KAZANANI KORUYAN YANLIŞ ELEME ADAYLARI")
    secilen_eleme_adaylari = []
    if len(basarili) < 8 or len(yanlis) < 8 or rejim_sayisi < 2:
        yanlis_analiz.append(
            f"• Örnek/rejim yetersiz: +%5 n={len(basarili)}, yanlış n={len(yanlis)}, "
            f"rejim={rejim_sayisi}; en az 8/8 ve 2 rejim bekleniyor."
        )
    elif eleme_adaylari:
        kullanilan_alanlar = set()
        for _, yanlis_eleme, kaz_koruma, ad, alan, isaret, esik in eleme_adaylari:
            if alan in kullanilan_alanlar:
                continue
            kullanilan_alanlar.add(alan)
            secilen_eleme_adaylari.append((yanlis_eleme, kaz_koruma, ad, alan, isaret, esik))
            onceki_seriler = (
                _YUZDE5_META.get("golge_veto_serileri", {})
                if isinstance(_YUZDE5_META.get("golge_veto_serileri", {}), dict)
                else {}
            )
            imza = f"{alan}:{isaret}"
            seri = int((onceki_seriler.get(imza) or {}).get("seri", 0) or 0) + 1
            durum = "TEKRAR DOĞRULANDI" if seri >= 2 else "İZLE"
            yanlis_analiz.append(
                f"• {ad} {isaret} {esik:.2f}: yanlışların %{yanlis_eleme:.1f}'ini eler | "
                f"kazananların %{kaz_koruma:.1f}'ini korur → {durum} ({min(seri, 2)}/2)"
            )
            if len(kullanilan_alanlar) >= 3:
                break
    else:
        yanlis_analiz.append("• Kazananların en az %80'ini koruyan güvenli bir tekli eleme eşiği bulunamadı.")
    yeni_veto_serileri = {}
    onceki_seriler = (
        _YUZDE5_META.get("golge_veto_serileri", {})
        if isinstance(_YUZDE5_META.get("golge_veto_serileri", {}), dict)
        else {}
    )
    for yanlis_eleme, kaz_koruma, ad, alan, isaret, esik in secilen_eleme_adaylari:
        imza = f"{alan}:{isaret}"
        seri = int((onceki_seriler.get(imza) or {}).get("seri", 0) or 0) + 1
        yeni_veto_serileri[imza] = {
            "seri": seri,
            "ad": ad,
            "isaret": isaret,
            "esik": round(float(esik), 4),
            "yanlis_eleme": round(float(yanlis_eleme), 2),
            "kazanan_koruma": round(float(kaz_koruma), 2),
            "son_planli_rapor_ts": planli_ts,
        }
    _YUZDE5_META["golge_veto_serileri"] = yeni_veto_serileri
    yanlis_analiz.append(
        "• İki raporda aynı alan/yön doğrulansa bile otomatik veto uygulanmaz; önce kaçıracağı kazananlar manuel incelenir."
    )
    yanlis_analiz_metni = "\n".join(yanlis_analiz)

    rapor_modu_adi = "RAPOR MODU ADAYI" if S49_RAPOR_MODU else "GERÇEK TELEGRAM"
    rejim_satirlari = [f"🌍 {rapor_modu_adi} PİYASA REJİMİ"]
    for rejim in ("Güçlü", "Yatay", "Zayıf"):
        grup = [x for x in tamam if str(x.get("piyasa_rejim", "")) == rejim]
        if not grup:
            rejim_satirlari.append(f"• {rejim}: veri yok")
            continue
        kaz = sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= 5.0)
        hatali = sum(
            1 for x in grup
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        )
        rejim_satirlari.append(
            f"• {rejim}: n={len(grup)} | +%5 %{kaz / len(grup) * 100.0:.1f} | "
            f"yanlış %{hatali / len(grup) * 100.0:.1f}"
        )
    rejim_satirlari.append("• Rejim sonuçları canlı AL kapısını otomatik değiştirmez; dönem etkisini ayırır.")
    rejim_metni = "\n".join(rejim_satirlari)

    # V32'nin ana yollarını aynı dönemde ayrı ölç. Rapor modunda bunlar
    # Telegram'a gönderilmeyen, fakat aynı girişten izlenen adaylardır.
    yol_satirlari = [
        "⚖️ V32 RAPOR MODU YOL KARŞILAŞTIRMASI"
        if S49_RAPOR_MODU else "⚖️ V32 CANLI YOL KARŞILAŞTIRMASI"
    ]
    for yol, etiket in (
        ("secili_al", "🟢 Seçili AL"),
        ("s49_ust_duzey", "💎 S49 Üst Düzey Fırsat"),
        ("s49_firsat", "⚡ S49 Fırsat"),
        ("v12_kurtarma", "🛟 V12 Teyitli Fırsat"),
    ):
        grup = [x for x in tamam if str(x.get("mesaj_kapisi", "")) == yol]
        bekleyen_yol = [x for x in acik if str(x.get("mesaj_kapisi", "")) == yol]
        if not grup:
            yol_satirlari.append(f"• {etiket}: tamamlanan yok | bekleyen={len(bekleyen_yol)}")
            continue
        kaz = sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= 5.0)
        kaz3 = sum(1 for x in grup if float(x.get("max_getiri", 0) or 0) >= 3.0)
        hatali = sum(
            1 for x in grup
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        )
        tepe = sum(float(x.get("max_getiri", 0) or 0) for x in grup) / len(grup)
        yol_satirlari.append(
            f"• {etiket}: n={len(grup)} | +%3 %{kaz3 / len(grup) * 100.0:.1f} | "
            f"+%5 %{kaz / len(grup) * 100.0:.1f} | "
            f"yanlış %{hatali / len(grup) * 100.0:.1f} | ort. tepe %{tepe:+.2f} | "
            f"bekleyen={len(bekleyen_yol)}"
        )
    guclu_devam = [x for x in tamam if x.get("s49_guclu_devam")]
    guclu_devam_acik = [x for x in acik if x.get("s49_guclu_devam")]
    if guclu_devam:
        gd5 = sum(
            1 for x in guclu_devam
            if float(x.get("max_getiri", 0) or 0) >= 5.0
        )
        gd3 = sum(
            1 for x in guclu_devam
            if float(x.get("max_getiri", 0) or 0) >= 3.0
        )
        gd_yanlis = sum(
            1 for x in guclu_devam
            if float(x.get("max_getiri", 0) or 0) < 5.0
            and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK
        )
        yol_satirlari.append(
            f"• 🚀 Güçlü Devam (ilk gözlemden >%{S49_UST_GUCLU_DEVAM_ESIK:.0f}): "
            f"n={len(guclu_devam)} | +%3 %{gd3 / len(guclu_devam) * 100.0:.1f} | "
            f"+%5 %{gd5 / len(guclu_devam) * 100.0:.1f} | "
            f"yanlış %{gd_yanlis / len(guclu_devam) * 100.0:.1f} | "
            f"bekleyen={len(guclu_devam_acik)}"
        )
    else:
        yol_satirlari.append(
            f"• 🚀 Güçlü Devam (ilk gözlemden >%{S49_UST_GUCLU_DEVAM_ESIK:.0f}): "
            f"tamamlanan yok | bekleyen={len(guclu_devam_acik)}"
        )
    yol_satirlari.append(
        "• Genel başarı tüm yollar birlikte; rapor modunda Telegram mesajı gönderilmeden ölçülür."
        if S49_RAPOR_MODU
        else "• Canlı Telegram: Üst Düzey, Elit ve V12 Teyitli; diğer yollar gölgede."
    )
    yol_satirlari.append("• %2 gölge testi ilk teknik gözlem fiyatını; canlı devam testi mesaj fiyatını kullanır. %2 tek başına yeni canlı kapı değildir.")
    gercek = _gercek_telegram_kayitlari(pencere_bas, pencere_son)
    for yol, ad, profil in (("s49_ust_duzey", "💎💎 Üst Düzey", "ust"), ("s49_ust_duzey", "💎 Elit", "elit"), ("v12_kurtarma", "🛟 V12 Teyitli", None)):
        g = [x for x in gercek if x.get("mesaj_kapisi") == yol and x.get("kod_surumu") in {"V55", "V56"} and (profil is None or x.get("s49_profil") == profil) and x.get("tamamlandi")]
        if g:
            n = len(g)
            oran = lambda h: 100 * sum(float(x.get("max_getiri", 0) or 0) >= h for x in g) / n
            yanlis = 100 * sum(float(x.get("max_getiri", 0) or 0) < 5 and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK for x in g) / n
            yol_satirlari.append(f"• V55/V56 gerçek {ad}: n={n} | +%3 %{oran(3):.1f} | +%5 %{oran(5):.1f} | +%10 %{oran(10):.1f} | yanlış %{yanlis:.1f}")
        else:
            yol_satirlari.append(f"• V55/V56 gerçek {ad}: tamamlanan yok")
    for ust, ad in ((True, "🏆 V12 Üst Düzey"), (False, "🛟 V12 Normal")):
        grup = [x for x in gercek if x.get("mesaj_kapisi") == "v12_kurtarma"
                and x.get("v12_ust_profil") is ust]
        n = len(grup)
        if n:
            hedefler = " | ".join(f"+%{h} %{100*sum(float(x.get('max_getiri', 0) or 0) >= h for x in grup)/n:.1f}" for h in (3, 5, 10))
            yan = sum(float(x.get("max_getiri", 0) or 0) < 5 and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK for x in grup)
            yol_satirlari.append(f"• {ad} gerçek: n={n} | {hedefler} | yanlış %{100*yan/n:.1f}")
        else:
            yol_satirlari.append(f"• {ad} gerçek: tamamlanan yok")
    ortak_v12 = [k for k in V12_KURTARMA_BEKLEYEN if k.get("ortak_onay") and k.get("olcum_durumu") == "tamamlandi" and pencere_bas <= float(k.get("teyit_zamani", 0) or 0) < pencere_son]
    if ortak_v12:
        n = len(ortak_v12)
        hit = sum(float(k.get("max_getiri", 0) or 0) >= 5 for k in ortak_v12)
        yan = sum(float(k.get("max_getiri", 0) or 0) < 5 and float(k.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK for k in ortak_v12)
        yol_satirlari.append(f"• Ortak S49+V12 (teyit fiyatı): n={n} | +%5 %{100*hit/n:.1f} | yanlış %{100*yan/n:.1f}")
    yol_metni = "\n".join(yol_satirlari)
    piyasa_ara_metni = piyasa_ara_rapor_satirlari(pencere_bas, pencere_son)
    teyit_metni = iki_asamali_teyit_raporu(tamam)

    v12_kuyruk_pencere = [
        x for x in V12_KURTARMA_BEKLEYEN
        if pencere_bas <= float(x.get("zaman", 0) or 0) < pencere_son
    ]
    v12_onaylanan = [x for x in v12_kuyruk_pencere if x.get("durum") == "golge_onaylandi"]
    v12_reddedilen = [x for x in v12_kuyruk_pencere if x.get("durum") == "reddedildi"]
    v12_s49_acilan = sum(1 for x in v12_kuyruk_pencere if x.get("durum") == "s49_normal_al")
    v12_bekleyen = sum(1 for x in v12_kuyruk_pencere if x.get("durum") == "bekliyor")
    red_neden_sayilari = {}
    for x in v12_reddedilen:
        neden = str(x.get("neden", "belirsiz") or "belirsiz")
        red_neden_sayilari[neden] = red_neden_sayilari.get(neden, 0) + 1
    red_ozet = sorted(red_neden_sayilari.items(), key=lambda z: z[1], reverse=True)[:3]

    # Son üç saatte başlayan kayıt rapor saatinde henüz tamamlanmayabilir. Bu
    # nedenle başarı grubunu başlangıca değil tamamlanma zamanına göre pencereye al.
    v12_tamam = [
        x for x in V12_KURTARMA_BEKLEYEN
        if x.get("olcum_durumu") == "tamamlandi"
        and pencere_bas <= float(x.get("tamamlanma_zamani", 0) or 0) < pencere_son
    ]
    v12_onay_tamam = [x for x in v12_tamam if x.get("durum") == "golge_onaylandi"]
    v12_red_tamam = [x for x in v12_tamam if x.get("durum") == "reddedildi"]

    def _v12_kazanan(x):
        return float(x.get("max_getiri", 0) or 0) >= 5.0

    def _v12_yanlis(x):
        return not _v12_kazanan(x) and float(x.get("min_getiri", 0) or 0) <= AL_YANLIS_SINYAL_ESIK

    onay_kaz = sum(1 for x in v12_onay_tamam if _v12_kazanan(x))
    onay_yanlis = sum(1 for x in v12_onay_tamam if _v12_yanlis(x))
    red_kaz = sum(1 for x in v12_red_tamam if _v12_kazanan(x))
    red_yanlis = sum(1 for x in v12_red_tamam if _v12_yanlis(x))
    tum_kaz = onay_kaz + red_kaz
    tum_yanlis = onay_yanlis + red_yanlis
    kazanan_koruma = onay_kaz / tum_kaz * 100.0 if tum_kaz else 0.0
    yanlis_eleme = red_yanlis / tum_yanlis * 100.0 if tum_yanlis else 0.0

    v12_kurtarma_metni = (
        "🛟 V12 TEYİT DENEYİ (CANLI + GÖLGE)\n"
        f"• Aday={len(v12_kuyruk_pencere)} | gölge onay={len(v12_onaylanan)} | "
        f"red={len(v12_reddedilen)} | S49 normale dönen={v12_s49_acilan} | bekleyen={v12_bekleyen} | "
        f"diğer={len(v12_kuyruk_pencere)-len(v12_onaylanan)-len(v12_reddedilen)-v12_s49_acilan-v12_bekleyen}\n"
    )
    if v12_tamam:
        onay_basari = onay_kaz / len(v12_onay_tamam) * 100.0 if v12_onay_tamam else 0.0
        onay_yanlis_oran = onay_yanlis / len(v12_onay_tamam) * 100.0 if v12_onay_tamam else 0.0
        v12_kurtarma_metni += (
            f"• Tamamlanan ölçüm={len(v12_tamam)} | onaylanan n={len(v12_onay_tamam)} | "
            f"+%5 %{onay_basari:.1f} | yanlış %{onay_yanlis_oran:.1f}\n"
            f"• Kazanan koruma %{kazanan_koruma:.1f} | yanlış eleme %{yanlis_eleme:.1f} | "
            f"reddedilip +%5 yapan={red_kaz}\n"
            "• Sonuç, onay/red gruplarını 5dk teyit fiyatından sonraki 3 saatte ölçer; gerçek Telegram ayrı raporlanır."
        )
    else:
        v12_kurtarma_metni += "• Henüz üç saatlik gölge ölçümü tamamlanmadı."
    if red_ozet:
        v12_kurtarma_metni += "\n• En sık red: " + "; ".join(
            f"{neden} (n={sayi})" for neden, sayi in red_ozet
        )

    tamamlanan_etiketi = "aday"
    rapor_modu_notu = (
        "\nRapor modu: Bu adaylar Telegram'a gönderilmedi; S49 koşulunu geçtikleri "
        "andaki fiyattan üç saat gölgede ölçüldü."
        if S49_RAPOR_MODU else ""
    )

    mesaj = (
        f"📊 3 GÜNLÜK +%5 YAKALAMA RAPORU — {YUZDE5_RAPOR_ETIKETI}\n\n"
        f"Tamamlanan {tamamlanan_etiketi}: {len(tamam)}\n"
        f"✅ +%5 yapan: {len(basarili)}\n"
        f"❌ Yanlış sinyal (-%{abs(AL_YANLIS_SINYAL_ESIK):.1f}): {len(yanlis)}\n"
        f"➖ Nötr/yetersiz: {len(notr)}\n"
        f"🎯 Ham +%5 başarı: %{oran:.1f}\n"
        f"⚠️ Yanlış sinyal oranı: %{yanlis_oran:.1f}\n"
        f"🧠 Net sinyal kalitesi: %{net_kalite:.1f}\n"
        f"📈 Ortalama tepe getiri: %{ort_tepe:+.2f}\n"
        f"📉 Ortalama dip getiri: %{ort_dip:+.2f}\n"
        f"Henüz tamamlanmayan: {len(acik)}\n\n"
        "⚡ HAREKET TEYİTLERİ\n"
        f"• Trend çok güçlü: +%5 %{_kosul_orani(basarili, _al_trend_cok_guclu):.0f} | yanlış %{_kosul_orani(yanlis, _al_trend_cok_guclu):.0f}\n"
        f"• Çift momentum: +%5 %{_kosul_orani(basarili, _al_cift_momentum):.0f} | yanlış %{_kosul_orani(yanlis, _al_cift_momentum):.0f}\n"
        f"• Momentum hızlanıyor: +%5 %{_bayrak_orani(basarili, 'momentum_hizlaniyor'):.0f} | yanlış %{_bayrak_orani(yanlis, 'momentum_hizlaniyor'):.0f}\n"
        f"• Lider güçleniyor: +%5 %{_bayrak_orani(basarili, 'lider_gucleniyor'):.0f} | yanlış %{_bayrak_orani(yanlis, 'lider_gucleniyor'):.0f}\n"
        f"• Hacim hızlanıyor: +%5 %{_bayrak_orani(basarili, 'hacim_hizlaniyor'):.0f} | yanlış %{_bayrak_orani(yanlis, 'hacim_hizlaniyor'):.0f}\n"
        f"• BTC farkı açılıyor: +%5 %{_bayrak_orani(basarili, 'btc_farki_aciliyor'):.0f} | yanlış %{_bayrak_orani(yanlis, 'btc_farki_aciliyor'):.0f}\n"
        f"• 60dk göreceli güç bonusu: +%5 %{_bayrak_orani(basarili, 'rel60_birlesik_uygun'):.0f} | "
        f"yanlış %{_bayrak_orani(yanlis, 'rel60_birlesik_uygun'):.0f}\n\n"
        f"{teyit_metni}\n\n"
        f"{v12_kurtarma_metni}\n\n"
        f"{yol_metni}\n\n"
        f"{rejim_metni}\n\n"
        f"{dusen_piyasa_metni}\n\n"
        f"{piyasa_ara_metni}\n\n"
        f"{yanlis_analiz_metni}\n\n"
        f"Not: Başarı = aday fiyatından sonraki 3 saat içinde en az +%5 tepe. "
        f"Yanlış = +%5 görmeden en az -%{abs(AL_YANLIS_SINYAL_ESIK):.1f} ters hareket."
        f"{rapor_modu_notu}"
    )

    print(mesaj)
    akis_satirlar=['\n📊 İki seviye / 48 saat sonuçları']
    for seviye in (1,2):
        grup=[k for k in AL_OGRENME_KAYITLARI if k.get('kayit_tipi')=='telegram' and k.get('s49_seviye')==seviye and pencere_bas-172800<=float(k.get('zaman',0))<pencere_son-172800 and (k.get('s49_uzun_akis_sonuc') or {}).get('son_zaman',0)>=float(k.get('zaman',0))+172800-300]
        akis_satirlar.append(s49_seviye_baslik(seviye)+' | n='+str(len(grup))+' | '+ ' | '.join(f'+%{h} temiz: {sum(bool(k["s49_uzun_akis_sonuc"].get("temiz_"+str(h))) for k in grup)}' for h in (5,10,20,30)))
    mesaj+='\n'.join(akis_satirlar)
    telegram_gonder(mesaj)

    _YUZDE5_META["son_rapor"] = planli_ts
    _YUZDE5_META["son_planli_rapor_ts"] = planli_ts
    _yuzde5_meta_kaydet(_YUZDE5_META)


def _grup_satiri(baslik, kayitlar):
    if not kayitlar:
        return f"{baslik}: veri yok"
    n = len(kayitlar)
    p4 = sum(1 for x in kayitlar if float(x.get("max_getiri", 0) or 0) >= 4) / n * 100
    p7 = sum(1 for x in kayitlar if float(x.get("max_getiri", 0) or 0) >= 7) / n * 100
    p10 = sum(1 for x in kayitlar if float(x.get("max_getiri", 0) or 0) >= 10) / n * 100
    son = [float(x.get("son_getiri", 0) or 0) for x in kayitlar if x.get("son_getiri") is not None]
    ust = [float(x.get("piyasa_ustu", 0) or 0) for x in kayitlar if x.get("piyasa_ustu") is not None]
    ort_son = sum(son) / len(son) if son else 0.0
    ort_ust = sum(ust) / len(ust) if ust else 0.0
    return f"{baslik}: n={n} | +%4 %{p4:.1f} | +%7 %{p7:.1f} | +%10 %{p10:.1f} | 3s %{ort_son:+.2f} | piyasa üstü %{ort_ust:+.2f}"


def rejim_raporu_gerekirse_gonder():
    global SON_REJIM_RAPOR_ZAMANI
    simdi = time.time()
    if simdi - SON_REJIM_RAPOR_ZAMANI < REJIM_RAPOR_ARALIGI:
        return

    SON_REJIM_RAPOR_ZAMANI = simdi
    tamam = [x for x in AL_OGRENME_KAYITLARI if x.get("tamamlandi") and x.get("son_getiri") is not None]
    # Ana rapor artık KÜMÜLATİF: eldeki tüm tamamlanmış AL kayıtlarını kullanır.
    # Son 24 saat sayısı ayrıca bilgi olarak gösterilir.
    gunluk = [x for x in tamam if simdi - float(x.get("tamamlanma_zamani", 0) or 0) <= 24 * 60 * 60]
    if not tamam:
        return

    rapor_kayitlari = tamam

    btc_guclu = [x for x in rapor_kayitlari if x.get("btc_rejim") == "Güçlü"]
    btc_yatay = [x for x in rapor_kayitlari if x.get("btc_rejim") == "Yatay"]
    btc_zayif = [x for x in rapor_kayitlari if x.get("btc_rejim") == "Zayıf"]
    piy_guclu = [x for x in rapor_kayitlari if x.get("piyasa_rejim") == "Güçlü"]
    piy_yatay = [x for x in rapor_kayitlari if x.get("piyasa_rejim") == "Yatay"]
    piy_zayif = [x for x in rapor_kayitlari if x.get("piyasa_rejim") == "Zayıf"]

    # 60dk göreceli güç bonusunu da tüm geçmiş tamamlanmış AL'larda ölç.
    rel2 = [x for x in rapor_kayitlari if int(x.get("goreceli_guc_bonus", 0) or 0) >= 2]
    rel1 = [x for x in rapor_kayitlari if int(x.get("goreceli_guc_bonus", 0) or 0) == 1]
    rel0 = [x for x in rapor_kayitlari if int(x.get("goreceli_guc_bonus", 0) or 0) == 0]

    edge = [float(x.get("piyasa_ustu", 0) or 0) for x in rapor_kayitlari if x.get("piyasa_ustu") is not None]
    ort_edge = sum(edge) / len(edge) if edge else 0.0
    piy = [float(x.get("piyasa_3s_getiri", 0) or 0) for x in rapor_kayitlari]
    ort_piy = sum(piy) / len(piy) if piy else 0.0

    if ort_edge >= 1.0:
        secicilik = "Güçlü"
    elif ort_edge >= 0.30:
        secicilik = "Orta"
    elif ort_edge > 0:
        secicilik = "Zayıf pozitif"
    else:
        secicilik = "Yok / negatif"

    if ort_piy >= 1.0 and ort_edge < 0.5:
        piyasa_etkisi = "Yüksek"
    elif abs(ort_piy) < 0.5 and ort_edge >= 0.5:
        piyasa_etkisi = "Düşük"
    else:
        piyasa_etkisi = "Orta / karışık"

    mesaj = (
        "📊 AL REJİM / SEÇİCİLİK RAPORU\n\n"
        + _grup_satiri("BTC Güçlü", btc_guclu) + "\n"
        + _grup_satiri("BTC Yatay", btc_yatay) + "\n"
        + _grup_satiri("BTC Zayıf", btc_zayif) + "\n\n"
        + _grup_satiri("Piyasa Güçlü", piy_guclu) + "\n"
        + _grup_satiri("Piyasa Yatay", piy_yatay) + "\n"
        + _grup_satiri("Piyasa Zayıf", piy_zayif) + "\n\n"
        + "🎯 60dk GÖRECELİ GÜÇ BONUSU\n"
        + _grup_satiri("Bonus +2 (BTC ve piyasa eşiği birlikte)", rel2) + "\n"
        + _grup_satiri("Bonus +1 (eşiklerden biri)", rel1) + "\n"
        + _grup_satiri("Bonus 0", rel0) + "\n\n"
        + f"🤖 Bot seçiciliği: {secicilik}\n"
        + f"🌍 Piyasa etkisi: {piyasa_etkisi}\n"
        + f"AL coinlerinin ortalama piyasa üstü 3s getirisi: %{ort_edge:+.2f}\n"
        + f"Bugün tamamlanan AL: {len(gunluk)}\n"
        + f"Toplam öğrenilmiş AL: {len(tamam)}"
    )
    print(mesaj)
    telegram_gonder(mesaj)


AL_OGRENME_KAYITLARI = _al_ogrenme_yukle()
V12_KURTARMA_BEKLEYEN = _v12_kurtarma_yukle()


STABLE_COINLER = [
    "USDT", "USDC", "FDUSD", "TUSD", "DAI", "USDP"
]




RSS_KAYNAKLARI = [
    "https://cointelegraph.com/rss",
    "https://www.coindesk.com/arc/outboundfeeds/rss/?outputType=xml"
]

POZITIF = [
    "listing", "listed", "binance", "coinbase", "partnership",
    "etf", "airdrop", "burn", "launch", "mainnet", "upgrade",
    "integration", "support", "investment", "funding", "approval",
    "adoption", "bullish", "surge", "rally"
]

NEGATIF = [
    "hack", "exploit", "lawsuit", "delist", "sec", "attack",
    "scam", "fraud", "investigation", "outage", "halted",
    "stopped", "shutdown", "pressure", "bearish", "loss",
    "dump", "decline", "crash", "selloff", "down", "weakness"
]


def _telegram_mesaj_parcalari(mesaj, limit=3900):
    """Uzun raporları Telegram sınırını aşmadan satır bazında böler."""
    metin = str(mesaj or "")
    if len(metin) <= limit:
        return [metin]
    parcalar = []
    aktif = ""
    for satir in metin.splitlines(keepends=True):
        while len(satir) > limit:
            if aktif:
                parcalar.append(aktif.rstrip())
                aktif = ""
            parcalar.append(satir[:limit].rstrip())
            satir = satir[limit:]
        if len(aktif) + len(satir) > limit:
            parcalar.append(aktif.rstrip())
            aktif = satir
        else:
            aktif += satir
    if aktif:
        parcalar.append(aktif.rstrip())
    return parcalar


def telegram_gonder(mesaj):
    if not BOT_TOKEN:
        print("TELEGRAM_BOT_TOKEN bulunamadı. Railway Variables kontrol et.")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    parcalar = _telegram_mesaj_parcalari(mesaj)

    basarili = False
    for chat_id in CHAT_IDS:
        for sira, parca in enumerate(parcalar, 1):
            try:
                metin = parca if len(parcalar) == 1 else f"📄 {sira}/{len(parcalar)}\n{parca}"
                r = requests.get(
                    url,
                    params={"chat_id": chat_id, "text": metin},
                    timeout=10
                )
                print(chat_id, r.text)
                basarili = basarili or (r.ok and bool(r.json().get("ok")))
            except Exception as e:
                print(chat_id, e)
    return basarili


def veri_getir(symbol, saat=24):
    simdi = int(time.time())
    url = (
        f"https://graph-api.btcturk.com/v1/klines/history?"
        f"symbol={symbol}&resolution=60&from={simdi - (saat * 3600)}&to={simdi}"
    )
    return requests.get(url, timeout=10).json()



def btc_degisimleri():
    """
    V4.25 BTC Gücü V2 için BTC'nin 1s, 3s ve 24s değişimini hesaplar.
    """
    try:
        d = veri_getir("BTCTRY", 24)
        c = d["c"]

        if len(c) < 24:
            return {"1s": 0, "3s": 0, "24s": 0}

        return {
            "1s": ((c[-1] - c[-2]) / c[-2]) * 100,
            "3s": ((c[-1] - c[-4]) / c[-4]) * 100,
            "24s": ((c[-1] - c[-24]) / c[-24]) * 100
        }
    except Exception:
        return {"1s": 0, "3s": 0, "24s": 0}


def btc_gucu_v2_hesapla(degisim1, degisim3, degisim24, btc_d):
    """
    V4.25 BTC Gücü V2.
    Sadece BTC'den güçlü mü sorusuna bakmaz; 1s, 3s ve 24s farkını 0-10 puana çevirir.
    """
    fark1 = degisim1 - btc_d.get("1s", 0)
    fark3 = degisim3 - btc_d.get("3s", 0)
    fark24 = degisim24 - btc_d.get("24s", 0)

    puan = 0

    if fark1 >= 0.5:
        puan += 2
    elif fark1 >= 0:
        puan += 1

    if fark3 >= 3:
        puan += 4
    elif fark3 >= 1.5:
        puan += 3
    elif fark3 >= 0.5:
        puan += 2

    if fark24 >= 5:
        puan += 4
    elif fark24 >= 3:
        puan += 3
    elif fark24 >= 1:
        puan += 2

    return min(puan, 10), fark1, fark3, fark24


def lider_skoru_hesapla(hacim_kat, degisim1, degisim3, degisim24, btc_fark1, btc_fark3, btc_fark24, zirve_yakin, yeni_zirve):
    """
    V4.25 Lider Skoru.
    Coinin sadece hareket edip etmediğini değil, piyasanın liderlerinden biri olup olmadığını ölçer.
    """
    puan = 0

    if btc_fark24 >= 5:
        puan += 3
    elif btc_fark24 >= 2:
        puan += 2

    if btc_fark3 >= 2:
        puan += 2
    elif btc_fark3 >= 1:
        puan += 1

    if degisim24 >= 6:
        puan += 2
    elif degisim24 >= 3:
        puan += 1

    if hacim_kat >= 10 and degisim1 >= 0 and degisim3 > 0:
        puan += 2
    elif hacim_kat >= 5 and degisim3 > 0:
        puan += 1

    if yeni_zirve:
        puan += 1
    elif zirve_yakin:
        puan += 0.5

    return min(puan, 10)





def guc_skoru_hesapla(
    hacim_kat,
    degisim1,
    degisim3,
    degisim24,
    btc_guc_skoru,
    lider_skoru,
    haber_skoru,
    satis_baskisi,
    btc_fark3=0,
    zirve_yakin=False,
    yeni_zirve=False
):
    """
    Son çalışan Coin Radar eşiklerine uyarlanmış 0-100 aday skoru.
    Momentum daha ağır, yüksek hacim ise momentum/liderlik teyidi olmadan tek başına ödüllendirilmez.
    """
    hacim_puan = min(hacim_kat / 10, 1) * 18
    momentum_puan = min(max(degisim3, 0) / 6, 1) * 34
    btc_puan = (btc_guc_skoru / 10) * 20
    lider_puan = (lider_skoru / 10) * 15
    haber_puan = (min(haber_skoru, 20) / 20) * 10

    toplam = hacim_puan + momentum_puan + btc_puan + lider_puan + haber_puan

    # Son Coin Radar: 3s momentum ana ayırıcı.
    if degisim3 >= 6:
        toplam += 6
    elif degisim3 >= 4:
        toplam += 3
    elif degisim3 >= 2:
        toplam += 1

    # Çok yüksek hacim tek başına güçlü aday sayılmaz.
    if hacim_kat >= 15 and degisim3 >= 6:
        toplam += 2
    elif hacim_kat >= 10 and degisim3 >= 4:
        toplam += 1
    elif hacim_kat >= 10 and degisim3 < 4 and lider_skoru < 7:
        toplam -= 4

    if btc_fark3 >= 4:
        toplam += 2
    elif btc_fark3 >= 2:
        toplam += 1

    if lider_skoru >= 7:
        toplam += 2
    elif lider_skoru >= 5:
        toplam += 1

    if zirve_yakin or yeni_zirve:
        toplam += 1

    if satis_baskisi:
        toplam -= 12

    return round(max(min(toplam, 100), 0), 2)



def kod_onerisi_kalite_katmani(aday, piyasa_medyan3=0.0):
    """S49 yerel ölçeğinde haftalık rapor bulgularını birleşik kalite puanına uygular.

    Raporun önerdiği tekil kriterler bonus/puan katkısıdır; 3dk veya 5dk eşiğinden
    en az biri ve toplam kalite eşiği dışında yeni sert veto eklenmez.
    """
    mikro = aday.get("mikro") or {}
    d3 = float(mikro.get("d3", 0) or 0)
    d5 = float(mikro.get("d5", 0) or 0)
    kal = float(aday.get("kalicilik_skoru", 0) or 0)
    ai = float(aday.get("ai_skoru", 0) or 0)
    devam = float(aday.get("devam_gucu", 0) or 0)
    radar = float(aday.get("radar_skoru", 0) or 0)
    btc_fark3 = float(aday.get("btc_fark3", 0) or 0)
    coin_btc_60 = float(aday.get("coin_btc_60", 0) or 0)
    coin_piyasa_60 = float(aday.get("coin_piyasa_60", 0) or 0)
    d3_ok = d3 >= KOD_ONERI_D3_ESIK
    d5_ok = d5 >= KOD_ONERI_D5_ESIK
    rejim = _rejim_etiketi(piyasa_medyan3)

    # S49'ın kendi Genel Güç formülü: aynı 0–100 ailesindeki AI, Devam,
    # Kalıcılık ve Radar puanlarından hesaplanır; ham genel_skor * 4 kullanılmaz.
    genel_guc = max(0.0, min(100.0,
        ai * 0.35 + devam * 0.25 + kal * 0.20 + radar * 0.20
    ))

    # S49 yerel Momentum Bloğu: 3dk/5dk hareketi ve ivme bayrakları.
    d3_parca = min(35.0, max(0.0, d3 / KOD_ONERI_D3_ESIK) * 35.0)
    d5_parca = min(35.0, max(0.0, d5 / KOD_ONERI_D5_TAM_PUAN_ESIK) * 35.0)
    momentum_blok = d3_parca + d5_parca
    if aday.get("momentum_hizlaniyor"):
        momentum_blok += 15.0
    if aday.get("hacim_hizlaniyor"):
        momentum_blok += 15.0
    momentum_blok = max(0.0, min(100.0, momentum_blok))

    # 55.87 eşiği, haftalık rapordaki Genel Güç / Momentum bloğudur:
    # 1/3/5/10dk yüzdeleri V12 raporundaki 0-nötr=50 dönüşümüyle birleştirilir.
    def _momentum_100(x):
        return max(0.0, min(100.0, 50.0 + 12.0 * float(x or 0)))
    d1 = float(mikro.get("d1", 0) or 0)
    d10 = float(mikro.get("d10", 0) or 0)
    momentum_kalite = (
        0.15 * _momentum_100(d1) + 0.25 * _momentum_100(d3)
        + 0.30 * _momentum_100(d5) + 0.30 * _momentum_100(d10)
    )

    # V12 raporundaki Kalıcılık bandı S49 verisinden yeniden hesaplanır.
    if 88 <= kal <= 94:
        kal_bant = 100.0
    elif 84 <= kal < 88:
        kal_bant = 75.0
    elif 95 <= kal <= 97:
        kal_bant = 55.0
    elif kal > 97:
        kal_bant = 35.0
    else:
        kal_bant = 50.0

    # Temel 0–100 birleşik puan.
    if d3 >= 0.80: d3_puan = 25.0
    elif d3 >= 0.50: d3_puan = 22.0
    elif d3_ok: d3_puan = 18.0
    elif d3 >= 0.15: d3_puan = 8.0
    else: d3_puan = 0.0

    if d5 >= 1.20: d5_puan = 20.0
    elif d5 >= 0.80: d5_puan = 17.0
    elif d5 >= KOD_ONERI_D5_TAM_PUAN_ESIK: d5_puan = 14.0
    elif d5_ok: d5_puan = 10.0
    elif d5 >= 0.25: d5_puan = 6.0
    else: d5_puan = 0.0

    # Rejimden bağımsız S49 Genel Güç ve Momentum Bloğu katkıları.
    genel_puan = genel_guc * 0.20
    momentum_puan = momentum_blok * 0.20

    # Kalıcılık temel puanı korunur. 09.10 raporunda bandın tam 100 olması
    # ayırıcı çıkmadığı için 100 bandına özel yüksek puan/bonus verilmez.
    if rejim == "Güçlü":
        kal_puan = 9.0 if kal >= 80 else 3.0
    else:
        kal_puan = 7.5

    # Momentum ve tüm-rejim Genel Güç eşikleri destek verir, tek başına veto etmez.
    # Genel Güç bonusu rejimlere göre üst üste bindirilmez; en fazla tek +5'tir.
    momentum_bonus = 5.0 if momentum_kalite >= KOD_ONERI_MOMENTUM_ESIK else 0.0
    genel_bonus = 5.0 if genel_guc >= KOD_ONERI_GENEL_ESIK_TUM else 0.0
    kalicilik_bonus = 0.0

    # BTC farkı + kısa momentum tek bir birleşik bonus olarak uygulanır.
    # Radar yalnız destekleyicidir; tek başına bonus veya AL üretemez.
    btc_momentum_temel = (
        btc_fark3 >= BTC_MOM_MIN_BTC_FARK3
        and (d3_ok or d5_ok or momentum_blok >= BTC_MOM_MIN_MOMENTUM_BLOK)
    )
    btc_momentum_bonus = BTC_MOM_BIRLESIK_BONUS if btc_momentum_temel else 0.0
    btc_momentum_radar_ok = radar >= BTC_MOM_MIN_RADAR

    # Momentum kalitesi ve BTC-momentum aynı kısa hareket ailesini ölçer.
    # İkisini toplayıp puanı şişirmek yerine yalnız yüksek olan tek bonusu kullan.
    birlesik_momentum_bonus = max(momentum_bonus, btc_momentum_bonus)

    # V18: Lider güçlenmesi iki ayrı raporda +%5 yapanları yanlış sinyallerden
    # ayırdı. 3dk momentum teyidiyle birlikteyse küçük öncelik bonusu verir;
    # tek başına AL üretmez ve kalite 76 eşiğini değiştirmez.
    lider_d3_bonus = (
        KOD_ONERI_LIDER_D3_BONUS
        if bool(aday.get("lider_gucleniyor")) and d3_ok
        else 0.0
    )

    # Assistant haftalık raporundaki iki göreceli alan büyük ölçüde aynı
    # hareketi ölçer. Çift puan şişmesi olmaması için yalnız ikisi birlikte
    # güçlüyse tek bonus verilir. Bu puan H'nin BEKLE/SAT kararını AL yapmaz.
    rel60_uygun = (
        coin_btc_60 >= REL60_BTC_ESIK
        and coin_piyasa_60 >= REL60_PIYASA_ESIK
    )
    rel60_bonus = REL60_BIRLESIK_BONUS if rel60_uygun else 0.0

    # Genel/Devam aynı aile kabul edildiği için OR ile tek canlı +5 destek
    # üretilir. ADX ayrı bir gölge karşılaştırmasıdır; puan üretmez.
    teknik = aday.get("teknik") or {}
    adx = float(teknik.get("adx", 0) or 0)
    haftalik_adx_ok = adx >= HAFTALIK_GOLGE_ADX_ESIK
    haftalik_guc_ok = (
        ai >= HAFTALIK_GOLGE_GENEL_ESIK
        or devam >= HAFTALIK_GOLGE_DEVAM_ESIK
    )
    haftalik_birlesik_ok = haftalik_adx_ok and haftalik_guc_ok
    haftalik_guc_bonus = HAFTALIK_GUC_BONUS if haftalik_guc_ok else 0.0

    kalite = round(max(0.0, min(100.0,
        d3_puan + d5_puan + genel_puan + momentum_puan + kal_puan
        + birlesik_momentum_bonus + genel_bonus + lider_d3_bonus + rel60_bonus
        + haftalik_guc_bonus
    )), 1)
    kalite_etiket = "🔥 ÇOK GÜÇLÜ" if kalite >= 85 else ("✅ GÜÇLÜ" if kalite >= KOD_ONERI_KALITE_MIN else "🟡 ZAYIF")

    aday["kod_oneri_d3_ok"] = d3_ok
    aday["kod_oneri_d5_ok"] = d5_ok
    aday["kod_oneri_genel_norm"] = round(genel_guc, 1)
    aday["kod_oneri_momentum_blok"] = round(momentum_blok, 1)
    aday["kod_oneri_momentum_kalite"] = round(momentum_kalite, 2)
    aday["kod_oneri_kalicilik_bant"] = round(kal_bant, 1)
    aday["kod_oneri_rejim"] = rejim
    aday["kod_oneri_kalicilik_uygun"] = kal_bant >= KOD_ONERI_KALICILIK_BANT_ESIK
    aday["kod_oneri_momentum_bonus"] = momentum_bonus
    aday["kod_oneri_btc_momentum_uygun"] = btc_momentum_temel
    aday["kod_oneri_btc_momentum_radar_uygun"] = btc_momentum_radar_ok
    aday["kod_oneri_btc_momentum_bonus"] = btc_momentum_bonus
    aday["kod_oneri_birlesik_momentum_bonus"] = birlesik_momentum_bonus
    aday["kod_oneri_genel_bonus"] = genel_bonus
    aday["kod_oneri_kalicilik_bonus"] = kalicilik_bonus
    aday["kod_oneri_lider_d3_bonus"] = lider_d3_bonus
    aday["kod_oneri_rel60_uygun"] = rel60_uygun
    aday["kod_oneri_rel60_bonus"] = rel60_bonus
    aday["haftalik_golge_adx_ok"] = haftalik_adx_ok
    aday["haftalik_golge_guc_ok"] = haftalik_guc_ok
    aday["haftalik_golge_birlesik_ok"] = haftalik_birlesik_ok
    aday["haftalik_guc_bonus"] = haftalik_guc_bonus
    aday["kod_oneri_kalite"] = kalite
    aday["kod_oneri_kalite_etiket"] = kalite_etiket

    if aday.get("karar") == "🟢 AL":
        nedenler = list(aday.get("nedenler", []))
        # Ana güvenli eşik: iki kısa momentum da zayıfsa mevcut AL, BEKLE olur.
        if not (d3_ok or d5_ok):
            aday["karar"] = "🟡 BEKLE"
            nedenler.append(f"Kısa momentum zayıf (3dk %{d3:+.2f}, 5dk %{d5:+.2f})")
            aday["nedenler"] = nedenler
            aday["kod_oneri_veto"] = True
            aday["kod_oneri_veto_nedeni"] = "momentum"
            return False
        if kalite < KOD_ONERI_KALITE_MIN:
            aday["karar"] = "🟡 BEKLE"
            nedenler.append(f"Birleşik kod öneri kalitesi düşük ({kalite:.1f} < {KOD_ONERI_KALITE_MIN:.0f})")
            aday["nedenler"] = nedenler
            aday["kod_oneri_veto"] = True
            aday["kod_oneri_veto_nedeni"] = "kalite"
            return False
        teyitler = []
        if d3_ok: teyitler.append("3dk")
        if d5_ok: teyitler.append("5dk")
        if btc_momentum_bonus:
            radar_ek = " + Radar ≥54.90" if btc_momentum_radar_ok else ""
            teyitler.append("BTC farkı ≥3.08 + kısa momentum" + radar_ek)
        elif momentum_bonus:
            teyitler.append("Genel Güç/Momentum Kalitesi ≥55.87")
        if genel_bonus:
            teyitler.append(f"Kod Genel Güç ≥{KOD_ONERI_GENEL_ESIK_TUM:.2f}")
        if lider_d3_bonus: teyitler.append("Lider güçleniyor + 3dk momentum")
        if rel60_bonus:
            teyitler.append(
                f"60dk göreceli güç (BTC ≥{REL60_BTC_ESIK:.2f}, piyasa ≥{REL60_PIYASA_ESIK:.2f})"
            )
        if haftalik_guc_bonus:
            teyitler.append(
                f"Genel ≥{HAFTALIK_GOLGE_GENEL_ESIK:.2f} veya "
                f"Devam ≥{HAFTALIK_GOLGE_DEVAM_ESIK:.2f}"
            )
        if teyitler:
            nedenler.append("Kod öneri teyidi: " + " + ".join(teyitler))
        aday["nedenler"] = nedenler

    aday["kod_oneri_veto"] = False
    aday["kod_oneri_veto_nedeni"] = ""
    return True


def neden_kontrolu(aday):
    """Telegram AL nedenlerini 10 ölçütte sayar; hacim dışı 5 ana ölçütten 3'ü şarttır."""
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    try:
        adx = float(teknik.get("adx", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        macd_hist = float(teknik.get("macd_hist", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
    except (TypeError, ValueError):
        adx = ema20 = ema50 = fiyat = macd_hist = d3 = d5 = 0.0

    checks = [
        (adx >= 30.0, "Trend çok güçlü"),
        (bool(aday.get("momentum_hizlaniyor")), "Momentum hızlanıyor"),
        (bool(aday.get("hacim_hizlaniyor")), "Hacim hızlanıyor"),
        (bool(aday.get("btc_farki_aciliyor")), "BTC farkı açılıyor"),
        (bool(aday.get("lider_gucleniyor")), "Lider güçleniyor"),
        (bool(aday.get("basamakli_trend")), "Basamaklı trend korunuyor"),
        (d3 >= KOD_ONERI_D3_ESIK, "3dk momentum pozitif"),
        (d5 >= KOD_ONERI_D5_ESIK, "5dk momentum pozitif"),
        (ema20 > ema50 and fiyat > ema20, "EMA trendi yukarı"),
        (macd_hist > 0, "MACD pozitif"),
    ]
    # Hacim hızlanması son raporlarda ayırıcı çıkmadı. Mesajda ve 10 neden
    # toplamında kalır; ana 5 artık trend, momentum, BTC farkı, liderlik ve
    # basamaklı trenddir.
    ana_etiketler = {
        "Trend çok güçlü", "Momentum hızlanıyor", "BTC farkı açılıyor",
        "Lider güçleniyor", "Basamaklı trend korunuyor",
    }
    ana_sayi = sum(1 for ok, ad in checks if ok and ad in ana_etiketler)
    saglanan = [ad for ok, ad in checks if ok]
    aday["neden_saglanan"] = saglanan
    aday["neden_sayi"] = len(saglanan)
    aday["neden_toplam"] = len(checks)
    aday["neden_ana_sayi"] = ana_sayi
    return ana_sayi >= 3


def dusen_piyasa_firsati_kapisi(aday):
    """Zayıf piyasada göreceli liderin kısa tepki mesajı için bağımsız kapı.

    Bu yol H motorunun AL demesini şart koşmaz; çünkü ana EMA trendi aşağıyken
    kısa tepkiyi yakalamayı amaçlar. Bunun karşılığında piyasa rejimi, iki ayrı
    60dk göreceli güç alanı, 3/5dk tepki ve temiz kısa teknik yapı birlikte
    zorunludur. Normal V31 başarısına karıştırılmaz, raporda ayrı ölçülür.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    rejim = str(PIYASA_ARA_DURUM.get("onayli_rejim", "") or "")
    try:
        fiyat = float(aday.get("fiyat", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        hacim = float(aday.get("hacim", 0) or 0)
        rel_btc = float(aday.get("coin_btc_60", 0) or 0)
        rel_piyasa = float(aday.get("coin_piyasa_60", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
    except (TypeError, ValueError):
        fiyat = ema20 = rsi = macd = radar = devam = hacim = 0.0
        rel_btc = rel_piyasa = d3 = d5 = -999.0

    kontroller = [
        (rejim in {"Zayıf", "Çok Zayıf"}, "piyasa rejimi doğrulanmış zayıf değil"),
        (rel_btc >= DUSEN_PIYASA_MIN_BTC_REL60,
         f"Coin-BTC 60dk {rel_btc:.2f} < {DUSEN_PIYASA_MIN_BTC_REL60:.2f}"),
        (rel_piyasa >= DUSEN_PIYASA_MIN_PIYASA_REL60,
         f"Coin-Piyasa 60dk {rel_piyasa:.2f} < {DUSEN_PIYASA_MIN_PIYASA_REL60:.2f}"),
        (d3 >= DUSEN_PIYASA_MIN_D3, f"3dk tepki %{d3:+.2f} yetersiz"),
        (d5 >= DUSEN_PIYASA_MIN_D5, f"5dk tepki %{d5:+.2f} yetersiz"),
        (max(d3, d5) >= DUSEN_PIYASA_MIN_TEPKI,
         f"3/5dk tepkiden hiçbiri %{DUSEN_PIYASA_MIN_TEPKI:.2f} değil"),
        (fiyat > ema20 > 0, "fiyat EMA20 üzerine dönemedi"),
        (macd > 0, "MACD kısa tepkiyi doğrulamıyor"),
        (45 <= rsi <= 72, f"RSI {rsi:.1f} kısa tepki bandı dışında"),
        (radar >= DUSEN_PIYASA_MIN_RADAR, f"Radar {radar:.1f} yetersiz"),
        (devam >= DUSEN_PIYASA_MIN_DEVAM, f"Devam {devam:.1f} yetersiz"),
        (hacim >= DUSEN_PIYASA_MIN_HACIM, f"Hacim {hacim:.2f}x yetersiz"),
        ("Yüksek" not in str(aday.get("risk", "") or ""), "risk yüksek"),
        (not bool(mikro.get("sisti", False)), "kısa hareket şişmiş"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["dusen_piyasa_firsati"] = uygun
    aday["dusen_piyasa_rejimi"] = rejim
    aday["dusen_piyasa_nedenleri"] = eksikler
    return uygun, eksikler


def ath_benzeri_kapisi(aday):
    """Yalnız ATH benzeri güçlü AL'ları Telegram'a geçirir.

    Sonuç keşif kaydına da yazılır. Kapı AL üretmez ve gölge izlemeyi durdurmaz.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    kategori = str(aday.get("radar_kategori", ""))

    try:
        hacim = float(aday.get("hacim", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        kalite = float(aday.get("kod_oneri_kalite", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        deg1 = float(aday.get("degisim1", 0) or 0)
        deg3 = float(aday.get("degisim3", 0) or 0)
        deg24 = float(aday.get("degisim24", 0) or 0)
    except (TypeError, ValueError):
        hacim = radar = ai = kalite = adx = 0.0
        deg1 = deg3 = deg24 = 999.0

    premium_profil = "Yıldız" in kategori or "Elit" in kategori
    cift_momentum = bool(aday.get("kod_oneri_d3_ok") and aday.get("kod_oneri_d5_ok"))
    gec_kalma_yok = (
        deg1 <= ATH_MAX_1SAAT
        and deg3 <= ATH_MAX_3SAAT
        and deg24 <= ATH_MAX_24SAAT
        and not mikro.get("sisti", False)
    )

    kontroller = [
        (premium_profil, "Yıldız/Elit profil yok"),
        (cift_momentum, "3dk ve 5dk birlikte güçlü değil"),
        (hacim >= ATH_MIN_HACIM, f"hacim {hacim:.2f}x < {ATH_MIN_HACIM:.1f}x"),
        (radar >= ATH_MIN_RADAR, f"Radar {radar:.1f} < {ATH_MIN_RADAR:.0f}"),
        (ai >= ATH_MIN_AI, f"AI {ai:.1f} < {ATH_MIN_AI:.0f}"),
        (kalite >= ATH_MIN_KOD_KALITE, f"Kod Kalitesi {kalite:.1f} < {ATH_MIN_KOD_KALITE:.0f}"),
        (adx >= ATH_MIN_ADX, f"ADX {adx:.1f} < {ATH_MIN_ADX:.0f}"),
        (int(aday.get("neden_ana_sayi", 0) or 0) >= 3, "önemli neden 3/5 altında"),
        (gec_kalma_yok, "hareket geç/şişmiş bölgede"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["ath_benzeri"] = uygun
    aday["ath_kapi_nedenleri"] = eksikler
    return uygun, eksikler


def guclu_erken_uyari_kapisi(aday):
    """GMT tipi erken ve kaliteli AL'ları korur; kendi başına AL üretmez.

    Kısa momentum geçmişi henüz oluşmadığında 0 görülebilir. Bu yol o durumda
    yüksek hacim + devam + kalıcılık + Rel +2 ve temiz teknik yapıyı birlikte
    ister. Böylece düşük hacimli Güçleniyor sinyalleri bu istisnadan geçemez.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    kategori = str(aday.get("radar_kategori", ""))

    try:
        hacim = float(aday.get("hacim", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        rel = int(aday.get("goreceli_guc_bonus", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        deg1 = float(aday.get("degisim1", 0) or 0)
        deg3 = float(aday.get("degisim3", 0) or 0)
        deg24 = float(aday.get("degisim24", 0) or 0)
        d1 = float(mikro.get("d1", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
    except (TypeError, ValueError):
        hacim = radar = ai = devam = kalicilik = adx = rsi = 0.0
        ema20 = ema50 = macd = fiyat = 0.0
        rel = 0
        deg1 = deg3 = deg24 = 999.0
        d1 = d3 = -999.0

    erken_profil = "Roket Adayı" in kategori or "Elit" in kategori
    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 50 <= rsi <= 75
    mikro_sonmuyor = not (d1 < -0.15 and d3 <= 0.10)
    gec_kalma_yok = (
        deg1 <= 8.0
        and deg3 <= 12.0
        and deg24 <= 30.0
        and not mikro.get("sisti", False)
    )

    kontroller = [
        (erken_profil, "Roket/Elit erken profil yok"),
        (hacim >= GUCLU_ERKEN_MIN_HACIM, f"hacim {hacim:.2f}x < {GUCLU_ERKEN_MIN_HACIM:.1f}x"),
        (radar >= GUCLU_ERKEN_MIN_RADAR, f"Radar {radar:.1f} < {GUCLU_ERKEN_MIN_RADAR:.0f}"),
        (ai >= GUCLU_ERKEN_MIN_AI, f"AI {ai:.1f} < {GUCLU_ERKEN_MIN_AI:.0f}"),
        (devam >= GUCLU_ERKEN_MIN_DEVAM, f"Devam {devam:.1f} < {GUCLU_ERKEN_MIN_DEVAM:.0f}"),
        (kalicilik >= GUCLU_ERKEN_MIN_KALICILIK, f"Kalıcılık {kalicilik:.1f} < {GUCLU_ERKEN_MIN_KALICILIK:.0f}"),
        (rel >= 2, "60dk göreceli güç +2 değil"),
        (adx >= GUCLU_ERKEN_MIN_ADX, f"ADX {adx:.1f} < {GUCLU_ERKEN_MIN_ADX:.0f}"),
        (teknik_temiz, "EMA/MACD/RSI erken teknik yapısı uygun değil"),
        (
            int(aday.get("neden_ana_sayi", 0) or 0) >= GUCLU_ERKEN_MIN_ANA_NEDEN,
            f"önemli neden {GUCLU_ERKEN_MIN_ANA_NEDEN}/5 altında",
        ),
        (mikro_sonmuyor, "kısa momentum sönüyor"),
        (gec_kalma_yok, "hareket geç/şişmiş bölgede"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["guclu_erken"] = uygun
    aday["guclu_erken_nedenleri"] = eksikler
    return uygun, eksikler


def goreceli_lider_kapisi(aday):
    """V11'in RLC tipi sakin fakat piyasadan güçlü ayrışan AL profilini korur.

    Bu yol yalnız H motorunun ilk kararında AL olan adaylara uygulanır. Mutlak
    hacmi şişirmek yerine 60dk BTC/piyasa ayrışmasını, kısa momentumu ve temiz
    teknik yapıyı birlikte ister. Risk etiketi bilgilendirmedir; gerçek emir yoktur.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    try:
        hacim = float(aday.get("hacim", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        kod_kalite = float(aday.get("kod_oneri_kalite", 0) or 0)
        btc_rel60 = float(aday.get("coin_btc_60", 0) or 0)
        piy_rel60 = float(aday.get("coin_piyasa_60", 0) or 0)
        rel = int(aday.get("goreceli_guc_bonus", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        d10 = float(mikro.get("d10", 0) or 0)
        deg1 = float(aday.get("degisim1", 0) or 0)
        deg3 = float(aday.get("degisim3", 0) or 0)
        deg24 = float(aday.get("degisim24", 0) or 0)
    except (TypeError, ValueError):
        hacim = radar = ai = devam = kalicilik = kod_kalite = 0.0
        btc_rel60 = piy_rel60 = adx = rsi = ema20 = ema50 = macd = fiyat = 0.0
        d3 = d5 = d10 = -999.0
        deg1 = deg3 = deg24 = 999.0
        rel = 0

    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 48 <= rsi <= 68
    momentum_temiz = (
        d3 >= KOD_ONERI_D3_ESIK
        and d5 >= KOD_ONERI_D5_ESIK
        and d10 >= 0
    )
    gec_kalma_yok = (
        0 < deg1 <= 6.0
        and 0 < deg3 <= 10.0
        and deg24 <= 30.0
        and not mikro.get("sisti", False)
    )
    kontroller = [
        (bool(aday.get("goreceli_on_alarm")) or rel >= 2, "göreceli lider ön alarmı yok"),
        (rel >= 2, "60dk göreceli güç +2 değil"),
        (btc_rel60 >= GORECELI_LIDER_MIN_BTC_60, f"BTC farkı {btc_rel60:+.2f} < +{GORECELI_LIDER_MIN_BTC_60:.1f}"),
        (piy_rel60 >= GORECELI_LIDER_MIN_PIYASA_60, f"piyasa farkı {piy_rel60:+.2f} < +{GORECELI_LIDER_MIN_PIYASA_60:.1f}"),
        (hacim >= GORECELI_LIDER_MIN_HACIM, f"hacim {hacim:.2f}x < {GORECELI_LIDER_MIN_HACIM:.2f}x"),
        (radar >= GORECELI_LIDER_MIN_RADAR, f"Radar {radar:.1f} < {GORECELI_LIDER_MIN_RADAR:.0f}"),
        (ai >= GORECELI_LIDER_MIN_AI, f"AI {ai:.1f} < {GORECELI_LIDER_MIN_AI:.0f}"),
        (devam >= GORECELI_LIDER_MIN_DEVAM, f"Devam {devam:.1f} < {GORECELI_LIDER_MIN_DEVAM:.0f}"),
        (kalicilik >= GORECELI_LIDER_MIN_KALICILIK, f"Kalıcılık {kalicilik:.1f} < {GORECELI_LIDER_MIN_KALICILIK:.0f}"),
        (kod_kalite >= KOD_ONERI_KALITE_MIN, f"Kod Kalitesi {kod_kalite:.1f} < {KOD_ONERI_KALITE_MIN:.0f}"),
        (adx >= GORECELI_LIDER_MIN_ADX, f"ADX {adx:.1f} < {GORECELI_LIDER_MIN_ADX:.0f}"),
        (teknik_temiz, "EMA/MACD/RSI göreceli lider yapısı uygun değil"),
        (momentum_temiz, "3-5-10dk momentum devamı uygun değil"),
        (int(aday.get("neden_ana_sayi", 0) or 0) >= GORECELI_LIDER_MIN_ANA_NEDEN,
         f"önemli neden {GORECELI_LIDER_MIN_ANA_NEDEN}/5 altında"),
        (gec_kalma_yok, "hareket geç/şişmiş bölgede"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["goreceli_lider_mesaj"] = uygun
    aday["goreceli_lider_nedenleri"] = eksikler
    return uygun, eksikler


def mikro_erken_uyari_kapisi(aday):
    """BAT tipi güçlü mikro başlangıçları geçirir; kendi başına AL üretmez."""
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    kategori = str(aday.get("radar_kategori", ""))

    try:
        hacim = float(aday.get("hacim", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        deg1 = float(aday.get("degisim1", 0) or 0)
        deg3 = float(aday.get("degisim3", 0) or 0)
        deg24 = float(aday.get("degisim24", 0) or 0)
        d1 = float(mikro.get("d1", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        d10 = float(mikro.get("d10", 0) or 0)
    except (TypeError, ValueError):
        hacim = radar = ai = devam = kalicilik = adx = rsi = 0.0
        ema20 = ema50 = macd = fiyat = 0.0
        deg1 = deg3 = deg24 = 999.0
        d1 = d3 = d5 = d10 = -999.0

    mikro_profil = "Mikro Erken" in kategori and bool(aday.get("mikro_aday"))
    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 50 <= rsi <= 68
    mikro_ivme = (
        d1 >= MIKRO_ERKEN_MIN_D1
        and d3 >= MIKRO_ERKEN_MIN_D3
        and d5 >= MIKRO_ERKEN_MIN_D5
        and 0.0 <= d10 <= 3.0
        and d3 > d10
    )
    gec_kalma_yok = (
        deg1 <= 6.0
        and deg3 <= 10.0
        and deg24 <= 30.0
        and not mikro.get("sisti", False)
    )

    kontroller = [
        (mikro_profil, "Mikro Erken profil/teyit yok"),
        (hacim >= MIKRO_ERKEN_MIN_HACIM, f"hacim {hacim:.2f}x < {MIKRO_ERKEN_MIN_HACIM:.2f}x"),
        (radar >= MIKRO_ERKEN_MIN_RADAR, f"Radar {radar:.1f} < {MIKRO_ERKEN_MIN_RADAR:.0f}"),
        (ai >= MIKRO_ERKEN_MIN_AI, f"AI {ai:.1f} < {MIKRO_ERKEN_MIN_AI:.0f}"),
        (devam >= MIKRO_ERKEN_MIN_DEVAM, f"Devam {devam:.1f} < {MIKRO_ERKEN_MIN_DEVAM:.0f}"),
        (kalicilik >= MIKRO_ERKEN_MIN_KALICILIK, f"Kalıcılık {kalicilik:.1f} < {MIKRO_ERKEN_MIN_KALICILIK:.0f}"),
        (adx >= MIKRO_ERKEN_MIN_ADX, f"ADX {adx:.1f} < {MIKRO_ERKEN_MIN_ADX:.0f}"),
        (teknik_temiz, "EMA/MACD/RSI mikro teknik yapısı uygun değil"),
        (mikro_ivme, "1-3-5dk güçlü erken ivme yapısı yok"),
        (
            int(aday.get("neden_ana_sayi", 0) or 0) >= MIKRO_ERKEN_MIN_ANA_NEDEN,
            f"önemli neden {MIKRO_ERKEN_MIN_ANA_NEDEN}/5 altında",
        ),
        (gec_kalma_yok, "hareket geç/şişmiş bölgede"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["mikro_erken_mesaj"] = uygun
    aday["mikro_erken_nedenleri"] = eksikler
    return uygun, eksikler


def v_donus_uyari_kapisi(aday):
    """Yalnız yapısal ve teknik olarak teyitli V dönüşlerini mesajlaştırır."""
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    kategori = str(aday.get("radar_kategori", ""))
    try:
        ai = float(aday.get("ai_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        d1 = float(mikro.get("d1", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        v_dusus = float(mikro.get("v_dusus", 0) or 0)
        v_toparlanma = float(mikro.get("v_toparlanma", 0) or 0)
        v_geri_alim = float(mikro.get("v_geri_alim", 0) or 0)
        v_hacim = float(mikro.get("v_hacim_orani", 0) or 0)
        hacim1x = float(mikro.get("hacim1x", 0) or 0)
    except (TypeError, ValueError):
        ai = devam = kalicilik = adx = rsi = 0.0
        ema20 = ema50 = macd = fiyat = d1 = d3 = 0.0
        v_dusus = v_toparlanma = v_geri_alim = v_hacim = hacim1x = 0.0

    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 48 <= rsi <= 68
    kontroller = [
        ("V Dönüş" in kategori and bool(aday.get("v_donus_adayi")), "V dönüş profili teyitli değil"),
        (v_dusus >= V_MIN_DUSUS, f"düşüş %{v_dusus:.2f} < %{V_MIN_DUSUS:.2f}"),
        (v_toparlanma >= V_MIN_TOPARLANMA, f"toparlanma %{v_toparlanma:.2f} < %{V_MIN_TOPARLANMA:.2f}"),
        (v_geri_alim >= V_MIN_GERI_ALIM, f"geri alım %{v_geri_alim:.1f} < %{V_MIN_GERI_ALIM:.0f}"),
        (v_hacim >= V_MIN_HACIM_ORANI or hacim1x >= 1.20, "toparlanma hacmi yetersiz"),
        (d1 > 0 and d3 > 0, "kısa momentum dönüşü pozitif değil"),
        (ai >= V_MIN_AI, f"AI {ai:.1f} < {V_MIN_AI:.0f}"),
        (devam >= V_MIN_DEVAM, f"Devam {devam:.1f} < {V_MIN_DEVAM:.0f}"),
        (kalicilik >= V_MIN_KALICILIK, f"Kalıcılık {kalicilik:.1f} < {V_MIN_KALICILIK:.0f}"),
        (adx >= V_MIN_ADX, f"ADX {adx:.1f} < {V_MIN_ADX:.0f}"),
        (teknik_temiz, "EMA/MACD/RSI dönüş teyidi uygun değil"),
        (int(aday.get("neden_ana_sayi", 0) or 0) >= V_MIN_ANA_NEDEN, f"önemli neden {V_MIN_ANA_NEDEN}/5 altında"),
        (not mikro.get("sisti", False), "dönüş kısa vadede şişmiş"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["v_donus_mesaj"] = uygun
    aday["v_donus_nedenleri"] = eksikler
    return uygun, eksikler


def secili_al_kapisi(aday):
    """Özel kalıplara sığmayan fakat genel olarak kaliteli H-AL'ları geçirir.

    Mutlak yüksek hacim şart değildir. Hacim hızlanması kalite puanında katkı
    verir; diğer kalite/teknik/risk/geç-kalma korumaları aynen korunur.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    try:
        radar = float(aday.get("radar_skoru", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        kod_kalite = float(aday.get("kod_oneri_kalite", 0) or 0)
        adx = float(teknik.get("adx", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        fiyat = float(aday.get("fiyat", 0) or 0)
        deg1 = float(aday.get("degisim1", 0) or 0)
        deg3 = float(aday.get("degisim3", 0) or 0)
        deg24 = float(aday.get("degisim24", 0) or 0)
    except (TypeError, ValueError):
        radar = ai = devam = kalicilik = kod_kalite = adx = rsi = 0.0
        ema20 = ema50 = macd = fiyat = 0.0
        deg1 = deg3 = deg24 = 999.0

    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 48 <= rsi <= 75
    en_az_bir_momentum = bool(aday.get("kod_oneri_d3_ok") or aday.get("kod_oneri_d5_ok"))
    gec_kalma_yok = (
        deg1 <= 8.0
        and deg3 <= 12.0
        and deg24 <= 30.0
        and not mikro.get("sisti", False)
    )
    kontroller = [
        (radar >= SECILI_AL_MIN_RADAR, f"Radar {radar:.1f} < {SECILI_AL_MIN_RADAR:.0f}"),
        (ai >= SECILI_AL_MIN_AI, f"AI {ai:.1f} < {SECILI_AL_MIN_AI:.0f}"),
        (devam >= SECILI_AL_MIN_DEVAM, f"Devam {devam:.1f} < {SECILI_AL_MIN_DEVAM:.0f}"),
        (kalicilik >= SECILI_AL_MIN_KALICILIK, f"Kalıcılık {kalicilik:.1f} < {SECILI_AL_MIN_KALICILIK:.0f}"),
        (kod_kalite >= KOD_ONERI_KALITE_MIN, f"Kod Kalitesi {kod_kalite:.1f} < {KOD_ONERI_KALITE_MIN:.0f}"),
        (adx >= SECILI_AL_MIN_ADX, f"ADX {adx:.1f} < {SECILI_AL_MIN_ADX:.0f}"),
        (teknik_temiz, "EMA/MACD/RSI genel teknik yapısı uygun değil"),
        (en_az_bir_momentum, "3dk/5dk momentum teyidi yok"),
        (int(aday.get("neden_ana_sayi", 0) or 0) >= SECILI_AL_MIN_ANA_NEDEN, f"önemli neden {SECILI_AL_MIN_ANA_NEDEN}/5 altında"),
        (str(aday.get("risk", "")) != "Yüksek", "risk yüksek"),
        (gec_kalma_yok, "hareket geç/şişmiş bölgede"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["secili_al_mesaj"] = uygun
    aday["secili_al_nedenleri"] = eksikler
    return uygun, eksikler


def s49_firsat_kapisi(aday):
    """Özel S49 kapılarına sığmayan güçlü H-AL adaylarını ikinci canlı yoldan geçirir.

    Bu yol Kod Kalitesi 76'yı sert veto yapmaz. H motorunun gerçek AL kararı,
    temiz risk, en az 2/5 ana neden, Kod Genel Güç ve 60dk ayrışma veya yüksek
    Devam Gücü birlikte aranır. 3dk ve 5dk momentumun birlikte negatif olması
    kesin red sebebidir.
    """
    mikro = aday.get("mikro") or {}
    try:
        genel = float(aday.get("kod_oneri_genel_norm", 0) or 0)
        devam = float(aday.get("devam_gucu", 0) or 0)
        ai = float(aday.get("ai_skoru", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        kalite = float(aday.get("kod_oneri_kalite", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        kalicilik = float(aday.get("kalicilik_skoru", 0) or 0)
        adx = float((aday.get("teknik") or {}).get("adx", 0) or 0)
        ana_neden = int(aday.get("neden_ana_sayi", 0) or 0)
    except (TypeError, ValueError):
        genel = devam = ai = d3 = d5 = kalite = radar = kalicilik = adx = 0.0
        ana_neden = 0

    rel60_guclu = bool(aday.get("kod_oneri_rel60_uygun"))
    devam_guclu = devam >= S49_FIRSAT_MIN_DEVAM
    momentum_birlikte_negatif = d3 < 0.0 and d5 < 0.0

    kontroller = [
        (aday.get("h_ilk_karar") == "🟢 AL", "H motoru AL değil"),
        (str(aday.get("risk", "")) != "Yüksek", "risk yüksek"),
        (ana_neden >= S49_FIRSAT_MIN_ANA_NEDEN,
         f"önemli neden {ana_neden}/5; en az {S49_FIRSAT_MIN_ANA_NEDEN} gerekli"),
        (genel >= S49_FIRSAT_MIN_GENEL,
         f"Kod Genel Güç {genel:.1f} < {S49_FIRSAT_MIN_GENEL:.2f}"),
        (rel60_guclu or devam_guclu,
         f"60dk göreceli güç yok ve Devam {devam:.1f} < {S49_FIRSAT_MIN_DEVAM:.2f}"),
        (not momentum_birlikte_negatif,
         f"3dk/5dk birlikte negatif ({d3:+.2f}/{d5:+.2f})"),
    ]
    eksikler = [neden for uygun, neden in kontroller if not uygun]
    uygun = not eksikler
    aday["s49_firsat_mesaj"] = uygun
    aday["s49_firsat_nedenleri"] = eksikler
    aday["s49_firsat_rel60"] = rel60_guclu
    aday["s49_firsat_devam"] = devam_guclu

    # Son raporda en güçlü ayrımı veren birleşim canlı Üst Düzey kapısıdır.
    # Hacim ve 5/10dk tam teyit sert kapı değildir. %2 üzeri yükseliş de veto
    # edilmez; ilk gözlemden farkı ayrıca Güçlü Devam etiketiyle ölçülür.
    ust_destekler = {
        "kod_kalite": kalite >= S49_UST_MIN_KOD_KALITE,
        "kod_genel": genel >= S49_UST_MIN_KOD_GENEL,
        "adx": adx >= S49_UST_MIN_ADX,
        "genel_devam": ai >= S49_UST_MIN_GENEL or devam >= S49_FIRSAT_MIN_DEVAM,
        "devam_tabani": devam >= S49_UST_MIN_DEVAM,
    }
    ust_destek = sum(1 for x in ust_destekler.values() if x)
    ust_duzey = bool(
        uygun
        and all(ust_destekler.values())
    )
    aday["s49_ust_duzey_firsat"] = ust_duzey
    aday["s49_ust_duzey_destek"] = ust_destek
    aday["s49_ust_duzey_toplam_destek"] = len(ust_destekler)
    aday["s49_ust_duzey_kosullar"] = ust_destekler
    # Kalıcılık=100 sert veto değildir; doygun/geç hareket olasılığı mesajda
    # görünür ve sonuç raporunda ayrı incelenir.
    aday["s49_ust_duzey_doygunluk"] = bool(kalicilik >= 99.5)
    return uygun, eksikler


def stable_coin_mi(symbol):
    coin = symbol.replace("TRY", "")
    return coin in STABLE_COINLER


def haber_puani(symbol):
    coin = symbol.replace("TRY", "").lower()
    puan = 0
    negatif_haber = False

    for kaynak in RSS_KAYNAKLARI:
        try:
            feed = feedparser.parse(kaynak)

            for item in feed.entries[:25]:
                baslik = item.title.lower()

                if coin in baslik:
                    puan += 8

                    for kelime in POZITIF:
                        if kelime in baslik:
                            puan += 5

                    for kelime in NEGATIF:
                        if kelime in baslik:
                            puan -= 15
                            negatif_haber = True
        except:
            pass

    puan = max(min(puan, 20), 0)

    if negatif_haber and puan < 10:
        puan = 0

    return puan



# ==========================================
# H MANTIĞI - TEKNİK ANALİZ KATMANI
# Commit: AI AL V3.2 - Roket RSI ust siniri 75
# Bu katman aday seçimini değiştirmez; Top 10 adayı analiz için zenginleştirir.
# ==========================================

def ema_hesapla(veriler, periyot):
    if len(veriler) < periyot:
        return None
    ema = sum(veriler[:periyot]) / periyot
    k = 2 / (periyot + 1)
    for fiyat in veriler[periyot:]:
        ema = fiyat * k + ema * (1 - k)
    return ema


def ema_serisi(veriler, periyot):
    if len(veriler) < periyot:
        return []
    sonuc = [None] * (periyot - 1)
    ema = sum(veriler[:periyot]) / periyot
    sonuc.append(ema)
    k = 2 / (periyot + 1)
    for fiyat in veriler[periyot:]:
        ema = fiyat * k + ema * (1 - k)
        sonuc.append(ema)
    return sonuc


def rsi_hesapla(kapanislar, periyot=14):
    if len(kapanislar) < periyot + 1:
        return None
    farklar = [kapanislar[i] - kapanislar[i - 1] for i in range(1, len(kapanislar))]
    kazanclar = [max(x, 0) for x in farklar]
    kayiplar = [max(-x, 0) for x in farklar]
    ort_kazanc = sum(kazanclar[:periyot]) / periyot
    ort_kayip = sum(kayiplar[:periyot]) / periyot
    for i in range(periyot, len(farklar)):
        ort_kazanc = ((ort_kazanc * (periyot - 1)) + kazanclar[i]) / periyot
        ort_kayip = ((ort_kayip * (periyot - 1)) + kayiplar[i]) / periyot
    if ort_kayip == 0:
        return 100.0
    rs = ort_kazanc / ort_kayip
    return 100 - (100 / (1 + rs))


def macd_hesapla(kapanislar):
    ema12 = ema_serisi(kapanislar, 12)
    ema26 = ema_serisi(kapanislar, 26)
    if not ema12 or not ema26:
        return None, None, None
    macd_seri = []
    for i in range(len(kapanislar)):
        if i < len(ema12) and i < len(ema26) and ema12[i] is not None and ema26[i] is not None:
            macd_seri.append(ema12[i] - ema26[i])
    if len(macd_seri) < 9:
        return None, None, None
    sinyal = ema_hesapla(macd_seri, 9)
    macd = macd_seri[-1]
    histogram = macd - sinyal if sinyal is not None else None
    return macd, sinyal, histogram


def atr_adx_hesapla(yuksekler, dusukler, kapanislar, periyot=14):
    if len(kapanislar) < (periyot * 2) + 1:
        return None, None
    tr, arti_dm, eksi_dm = [], [], []
    for i in range(1, len(kapanislar)):
        yukari = yuksekler[i] - yuksekler[i - 1]
        asagi = dusukler[i - 1] - dusukler[i]
        arti_dm.append(yukari if yukari > asagi and yukari > 0 else 0)
        eksi_dm.append(asagi if asagi > yukari and asagi > 0 else 0)
        tr.append(max(
            yuksekler[i] - dusukler[i],
            abs(yuksekler[i] - kapanislar[i - 1]),
            abs(dusukler[i] - kapanislar[i - 1])
        ))

    atr = sum(tr[:periyot]) / periyot
    arti_s = sum(arti_dm[:periyot])
    eksi_s = sum(eksi_dm[:periyot])
    dxler = []

    for i in range(periyot, len(tr)):
        atr = ((atr * (periyot - 1)) + tr[i]) / periyot
        arti_s = arti_s - (arti_s / periyot) + arti_dm[i]
        eksi_s = eksi_s - (eksi_s / periyot) + eksi_dm[i]
        arti_di = 100 * (arti_s / (atr * periyot)) if atr else 0
        eksi_di = 100 * (eksi_s / (atr * periyot)) if atr else 0
        toplam = arti_di + eksi_di
        dxler.append(100 * abs(arti_di - eksi_di) / toplam if toplam else 0)

    if len(dxler) < periyot:
        return atr, None
    adx = sum(dxler[:periyot]) / periyot
    for dx in dxler[periyot:]:
        adx = ((adx * (periyot - 1)) + dx) / periyot
    return atr, adx


def teknik_analiz_hesapla(symbol):
    try:
        d = veri_getir(symbol, 120)
        c = d.get("c", [])
        h = d.get("h", [])
        l = d.get("l", [])
        if len(c) < 55 or len(h) != len(c) or len(l) != len(c):
            return None

        ema20 = ema_hesapla(c, 20)
        ema50 = ema_hesapla(c, 50)
        rsi = rsi_hesapla(c, 14)
        macd, macd_sinyal, macd_hist = macd_hesapla(c)
        atr, adx = atr_adx_hesapla(h, l, c, 14)
        fiyat = c[-1]
        atr_yuzde = (atr / fiyat) * 100 if atr is not None and fiyat else None

        return {
            "ema20": round(ema20, 6) if ema20 is not None else None,
            "ema50": round(ema50, 6) if ema50 is not None else None,
            "rsi": round(rsi, 2) if rsi is not None else None,
            "macd": round(macd, 6) if macd is not None else None,
            "macd_sinyal": round(macd_sinyal, 6) if macd_sinyal is not None else None,
            "macd_hist": round(macd_hist, 6) if macd_hist is not None else None,
            "adx": round(adx, 2) if adx is not None else None,
            "atr": round(atr, 6) if atr is not None else None,
            "atr_yuzde": round(atr_yuzde, 2) if atr_yuzde is not None else None
        }
    except Exception as e:
        print(f"Teknik analiz hata ({symbol}):", e)
        return None


# ==========================================
# H MANTIĞI - KARAR MOTORU
# Radar ilk adayları bulur; bu katman teknik yapıyı AL / BEKLE / SAT-PAS kararına çevirir.
# ==========================================

def h_karar_hesapla(aday):
    """
    AI karar motoru V3 - bağımsız AL teyidi.
    Amaç: Coin Radar adayını otomatik onaylamak yerine bağımsız teknik AL teyidi vermek.
    AVNT/ENA gibi zayıf devam teyitlerinde AL'ı zorlaştırır;
    NAP/MIRA gibi güçlü trendleri ve H gibi istisnai Yıldız devamlarını korur.
    """
    teknik = aday.get("teknik")
    if not teknik:
        return {
            "ai_skoru": 0,
            "karar": "🟡 BEKLE",
            "risk": "Bilinmiyor",
            "nedenler": ["Teknik veri yetersiz"]
        }

    ema20 = teknik.get("ema20")
    ema50 = teknik.get("ema50")
    rsi = teknik.get("rsi")
    macd_hist = teknik.get("macd_hist")
    adx = teknik.get("adx")
    atr_yuzde = teknik.get("atr_yuzde")

    fiyat = aday.get("fiyat", 0)
    radar = aday.get("radar_skoru", 0)
    kategori = aday.get("radar_kategori", "")
    lider = aday.get("lider_skoru", 0)
    deg1 = aday.get("degisim1", 0)
    deg3 = aday.get("degisim3", 0)
    deg24 = aday.get("degisim24", 0)

    skor = 20.0
    nedenler = []

    # 1) Radar kalitesi: artık taban skoru şişirmiyor.
    skor += max(0, min((radar - 55) * 0.50, 20))

    # Radar alarm seviyesine küçük kalite bonusu.
    if "Yıldız" in kategori:
        skor += 10
        nedenler.append("Radar Yıldız")
    elif "Elit" in kategori:
        skor += 6
    elif "Trader" in kategori:
        skor += 4
    elif "Roket" in kategori:
        skor += 2

    # 2) EMA: önemli ama tek başına veto değil.
    if ema20 is not None and ema50 is not None:
        if ema20 > ema50:
            skor += 12
            nedenler.append("EMA trendi yukarı")
        else:
            skor -= 8
            nedenler.append("EMA trendi aşağı")

        if fiyat and ema20:
            if fiyat > ema20:
                skor += 4
            else:
                skor -= 5

    # 3) RSI: 50-65 en temiz giriş bölgesi.
    if rsi is not None:
        if 50 <= rsi <= 65:
            skor += 12
            nedenler.append("RSI sağlıklı güçlü bölgede")
        elif 45 <= rsi < 50:
            skor += 5
        elif 65 < rsi <= 72:
            skor += 6
            nedenler.append("RSI güçlü ama ısınıyor")
        elif 72 < rsi <= 78:
            skor += 1
            nedenler.append("RSI yüksek")
        elif 78 < rsi <= 85:
            skor -= 7
            nedenler.append("RSI aşırı alıma yakın")
        elif rsi > 85:
            skor -= 12
            nedenler.append("RSI aşırı alım")
        elif rsi < 40:
            skor -= 10
            nedenler.append("RSI zayıf")

    # 4) MACD: devam teyidi.
    macd_pozitif = macd_hist is not None and macd_hist > 0
    if macd_hist is not None:
        if macd_pozitif:
            skor += 12
            nedenler.append("MACD pozitif")
        else:
            skor -= 14
            nedenler.append("MACD negatif")

    # 5) ADX: AL kararının ana ayırıcılarından biri.
    if adx is not None:
        if adx >= 40:
            skor += 18
            nedenler.append("Trend çok güçlü")
        elif adx >= 30:
            skor += 14
            nedenler.append("Trend çok güçlü")
        elif adx >= 25:
            skor += 9
            nedenler.append("Trend güçlü")
        elif adx >= 20:
            skor += 3
            nedenler.append("Trend orta")
        else:
            skor -= 8
            nedenler.append("Trend gücü düşük")

    # 6) ATR: sağlıklı hareketi ödüllendir, aşırı oynaklığı azalt.
    if atr_yuzde is not None:
        if 1 <= atr_yuzde <= 4.5:
            skor += 5
        elif atr_yuzde > 7:
            skor -= 10
            nedenler.append("Volatilite çok yüksek")
        elif atr_yuzde > 5:
            skor -= 5
            nedenler.append("Volatilite yüksek")

    # 7) Göreceli güç ve liderlik.
    if aday.get("btcden_guclu"):
        skor += 4

    if lider >= 7:
        skor += 5
    elif lider >= 5:
        skor += 2

    # 8) Momentum kalitesi.
    # Çok yükselmiş olmak tek başına kötü değildir; devam gücü varsa H gibi hareketler korunur.
    if 1 <= deg1 <= 4:
        skor += 5
    elif 4 < deg1 <= 8:
        skor += 2
    elif deg1 > 8:
        skor -= 4

    if 3 <= deg3 <= 8:
        skor += 7
    elif 8 < deg3 <= 15:
        skor += 4
    elif deg3 > 15:
        skor += 1

    if deg24 > 30:
        skor -= 5

    # ADX düşükken 100/100 görünmesini engelle.
    if adx is not None:
        if adx < 20:
            skor = min(skor, 74)
        elif adx < 25:
            skor = min(skor, 82)
        elif adx < 30 and "Yıldız" not in kategori:
            skor = min(skor, 90)

    skor = round(max(0, min(skor, 100)), 1)

    # --------------------------------------------------
    # AL KAPISI V3
    # Radar adayı bulur; AI Assistant bağımsız teknik teyit ister.
    # Amaç: Radar'a düşen her coine otomatik AL dememek.
    # --------------------------------------------------
    ema_yukari = (
        ema20 is not None
        and ema50 is not None
        and ema20 > ema50
        and fiyat > ema20
    )

    rsi_temiz = rsi is not None and 48 <= rsi <= 75
    rsi_kabul = rsi is not None and 45 <= rsi <= 75

    # Normal Radar adayında artık daha sıkı teknik teyit:
    # EMA yukarı + sağlıklı RSI + güçlü ADX + pozitif MACD + yüksek AI skoru.
    normal_al = (
        not aday.get("erken_aday", False)
        and ema_yukari
        and rsi_temiz
        and macd_pozitif
        and adx is not None
        and adx >= 27
        and skor >= 80
    )

    # Çok güçlü Elit sinyalde RSI biraz daha geniş olabilir,
    # ama EMA ve trend teyidi yine zorunlu.
    elit_al = (
        "Elit" in kategori
        and radar >= 82
        and ema_yukari
        and rsi_kabul
        and macd_pozitif
        and adx is not None
        and adx >= 28
        and skor >= 85
    )

    # Yıldız istisnası:
    # H örneğinde olduğu gibi çok güçlü devam hareketlerinde EMA aşağı olsa bile
    # Radar + liderlik + ADX + MACD + momentum birlikte güçlü ise AL korunabilir.
    yildiz_istisna = (
        "Yıldız" in kategori
        and radar >= 90
        and lider >= 7
        and aday.get("btcden_guclu")
        and macd_pozitif
        and adx is not None
        and adx >= 28
        and rsi is not None
        and rsi >= 50
        and deg3 >= 8
        and skor >= 85
    )

    # Early Capture ayrı tutulur:
    # erken yakalamanın amacı daha düşük Radar skorunda teknik güçlenmeyi yakalamak.
    # Bu yüzden Radar yüksekliği değil, temiz teknik yapı aranır.
    erken_al = (
        aday.get("erken_aday", False)
        and ema_yukari
        and rsi is not None
        and 48 <= rsi <= 70
        and macd_pozitif
        and adx is not None
        and adx >= 30
        and skor >= 80
    )

    # Mikro Erken istisnası:
    # Dakikalık hareket henüz saatlik Radar skorunu tam oluşturmadan yakalanabilir.
    # ADX gecikmeli bir gösterge olduğu için eşik biraz daha düşük; buna karşılık
    # güçlü mikro skor + fiyat/hacim ivmesi birlikte zorunludur.
    mikro = aday.get("mikro") or {}
    mikro_erken_al = (
        aday.get("mikro_aday", False)
        and "Mikro Erken" in kategori
        and ema_yukari
        and rsi is not None
        and 47 <= rsi <= 72
        and macd_pozitif
        and adx is not None
        and adx >= 24
        and skor >= 76
        and float(mikro.get("skor", 0) or 0) >= 62
        and float(mikro.get("d1", 0) or 0) >= 0.15
        and float(mikro.get("d3", 0) or 0) >= 0.35
        and float(mikro.get("d5", 0) or 0) >= 0.45
        and not mikro.get("sisti", False)
        and (mikro.get("fiyat_ivme") or mikro.get("basamak"))
        and (mikro.get("hacim_ivmeleniyor") or float(mikro.get("hacim1x", 0) or 0) >= 1.40)
    )

    # V dönüş yolu mum sayısına değil tepe-dip-toparlanma geometrisine dayanır.
    v_donus_al = (
        aday.get("v_donus_adayi", False)
        and "V Dönüş" in kategori
        and ema_yukari
        and rsi is not None
        and 48 <= rsi <= 68
        and macd_pozitif
        and adx is not None
        and adx >= V_MIN_ADX
        and skor >= V_MIN_AI
        and float(mikro.get("d1", 0) or 0) > 0
        and float(mikro.get("d3", 0) or 0) > 0
        and not mikro.get("sisti", False)
    )

    if normal_al or elit_al or yildiz_istisna or erken_al or mikro_erken_al or v_donus_al:
        karar = "🟢 AL"
    elif skor >= 55:
        karar = "🟡 BEKLE"
    else:
        karar = "🔴 SAT / PAS"

    # Risk sadece bilgilendirme; Telegram yalnızca AL kararında konuşuyor.
    if atr_yuzde is None:
        risk = "Bilinmiyor"
    elif atr_yuzde <= 3:
        risk = "Düşük"
    elif atr_yuzde <= 5:
        risk = "Orta"
    else:
        risk = "Yüksek"

    if not nedenler:
        nedenler.append("Teknik göstergeler karışık")

    return {
        "ai_skoru": skor,
        "karar": karar,
        "risk": risk,
        "nedenler": nedenler[:4]
    }


def _v12_golge_kapisi(aday):
    """V12 Hybrid'in ikinci kapısını mesaj üretmeden aynı aday üzerinde sınar."""
    if aday.get("h_ilk_karar") != "🟢 AL":
        return False, "H motoru AL değil"
    if "Yüksek" in str(aday.get("risk", "") or ""):
        return False, "Risk Yüksek"
    if float(aday.get("devam_gucu", 0) or 0) < 60:
        return False, "Devam <60"
    # S49 adayında V12'nin eski al_odak_puani alanı yoksa aynı ölçekteki
    # hesaplanmış devam_gucu kullanılır; alan yok diye bütün V12 gölgeleri düşmez.
    al_odak = float(aday.get("al_odak_puani", aday.get("devam_gucu", 0)) or 0)
    if al_odak < 62:
        return False, "Ana devam <62"

    mikro = aday.get("mikro") or {}
    if float(mikro.get("d3", 0) or 0) <= -0.40 and float(mikro.get("d5", 0) or 0) <= -0.40:
        return False, "3/5dk birlikte negatif"
    if int(aday.get("btc_sok_puani", 0) or 0) >= 30:
        return False, "BTC şoku"
    if "SAHTE KIRILIM" in str(aday.get("piyasa_devam_etiket", "") or ""):
        return False, "Piyasa sahte kırılım"

    hareket_teyit = sum([
        bool(aday.get("momentum_hizlaniyor")),
        bool(aday.get("btc_farki_aciliyor")),
        bool(aday.get("lider_gucleniyor")),
        bool(aday.get("hacim_hizlaniyor")),
    ])
    if int(aday.get("goreceli_guc_bonus", 0) or 0) < 1 and hareket_teyit < 1:
        return False, "Göreceli/hareket teyidi yok"
    return True, "V12 Hybrid gölge onay"


def btc_momentum_bekle_golge_etiketle(aday):
    """H=BEKLE adaylarında rapor onaylı BTC ayrışma ilişkilerini ölçer.

    Telegram mesajı veya AL kararı üretmez. H'nin SAT/PAS kararını, yüksek
    riski ve bozuk temel teknik yapıyı kesin olarak dışarıda bırakır. Dört
    ilişki ayrı kaydedilir; sonraki raporda hangisinin gerçekten ayırdığı
    görülebilir.
    """
    teknik = aday.get("teknik") or {}
    mikro = aday.get("mikro") or {}
    h_karar = str(aday.get("h_ilk_karar", "") or "")
    risk = str(aday.get("risk", "") or "")
    try:
        fiyat = float(aday.get("fiyat", 0) or 0)
        radar = float(aday.get("radar_skoru", 0) or 0)
        btc_fark3 = float(aday.get("btc_fark3", 0) or 0)
        momentum_blok = float(aday.get("kod_oneri_momentum_blok", 0) or 0)
        d3 = float(mikro.get("d3", 0) or 0)
        d5 = float(mikro.get("d5", 0) or 0)
        ema20 = float(teknik.get("ema20", 0) or 0)
        ema50 = float(teknik.get("ema50", 0) or 0)
        macd = float(teknik.get("macd_hist", 0) or 0)
        rsi = float(teknik.get("rsi", 0) or 0)
    except (TypeError, ValueError):
        fiyat = radar = btc_fark3 = momentum_blok = 0.0
        d3 = d5 = ema20 = ema50 = macd = rsi = 0.0

    h_bekle = "BEKLE" in h_karar
    teknik_temiz = ema20 > ema50 and fiyat > ema20 and macd > 0 and 48 <= rsi <= 75
    temel_uygun = (
        h_bekle
        and "Yüksek" not in risk
        and teknik_temiz
        and btc_fark3 >= BTC_MOM_MIN_BTC_FARK3
    )
    d3_eslesme = bool(temel_uygun and d3 >= KOD_ONERI_D3_ESIK)
    d5_eslesme = bool(temel_uygun and d5 >= KOD_ONERI_D5_ESIK)
    blok_eslesme = bool(temel_uygun and momentum_blok >= BTC_MOM_MIN_MOMENTUM_BLOK)
    radar_eslesme = bool(temel_uygun and radar >= BTC_MOM_MIN_RADAR)
    herhangi = bool(d3_eslesme or d5_eslesme or blok_eslesme or radar_eslesme)

    aday["btc_mom_bekle_golge"] = herhangi
    aday["btc_mom_bekle_d3"] = d3_eslesme
    aday["btc_mom_bekle_d5"] = d5_eslesme
    aday["btc_mom_bekle_blok"] = blok_eslesme
    aday["btc_mom_bekle_radar"] = radar_eslesme
    aday["btc_mom_bekle_teknik_temiz"] = teknik_temiz
    aday["btc_mom_bekle_neden"] = (
        "H=BEKLE + BTC farkı/momentum gölge adayı" if herhangi
        else "Gölge BTC-momentum şartları tamamlanmadı"
    )
    return herhangi


def capraz_bot_golge_etiketle(aday):
    """Üç eski botun aynı verideki AL kararını yalnız öğrenme etiketi olarak üretir.

    Bu fonksiyon S49 kararını veya Telegram mesajını değiştirmez. Ayrı Railway
    servislerinin saniyesi saniyesine tarama zamanını kopyalamaz; aynı aday ve
    aynı teknik veri üzerinde eski kuralları karşılaştırmalı olarak sınar.
    """
    h_al = aday.get("h_ilk_karar") == "🟢 AL"
    kategori = str(aday.get("radar_kategori", "") or "")

    # V11: H motorunun normal/erken/mikro AL yollarını doğrudan mesajlıyordu.
    v11 = bool(h_al and "V Dönüş" not in kategori)

    # Main13'te Mikro Erken ve V Dönüş yolu yoktu; klasik Radar/Çoklu Güç AL'ı izlenir.
    main13 = bool(
        h_al
        and "Mikro Erken" not in kategori
        and "V Dönüş" not in kategori
        and not (
            aday.get("mikro_on_alarm")
            and not aday.get("orijinal_erken_aday")
            and not aday.get("guc_havuzu_adayi")
        )
    )

    v12, v12_neden = _v12_golge_kapisi(aday)
    botlar = []
    if v11:
        botlar.append("V11")
    if v12:
        botlar.append("V12")
    if main13:
        botlar.append("MAIN13")

    aday["golge_v11_al"] = v11
    aday["golge_v12_al"] = bool(v12)
    aday["golge_main13_al"] = main13
    aday["golge_botlar"] = botlar
    aday["golge_v12_neden"] = v12_neden
    aday["golge_herhangi_al"] = bool(botlar)
    return botlar


# V57: isolated paper portfolios; no private API or real orders.
PAPER_FILE = os.getenv('S49_V59_PAPER_FILE', os.path.join(_AL_DEFAULT_DIR, 's49_v59_paper.json'))
PAPER_FEE = float(os.getenv('S49_PAPER_FEE', '0.002'))
PAPER_SLIP = float(os.getenv('S49_PAPER_SLIP', '0.001'))
PAPER_MODES = ('Sabit3','Sabit5','Parcali','Dinamik')
PAPER = None
PAPER_REGIME = None
PAPER_REGIME_TIME = 0

def paper_save():
    os.makedirs(os.path.dirname(os.path.abspath(PAPER_FILE)), exist_ok=True)
    with open(PAPER_FILE+'.tmp','w',encoding='utf-8') as f:
        json.dump(PAPER,f,ensure_ascii=False)
    os.replace(PAPER_FILE+'.tmp',PAPER_FILE)

def paper_load():
    global PAPER
    if PAPER is not None: return
    if os.path.exists(PAPER_FILE):
        with open(PAPER_FILE,encoding='utf-8') as f: PAPER=json.load(f)
    else:
        PAPER={'books':{m+'_'+g:{'cash':80000.,'open':{},'closed':[],'skipped':0,'peak':80000.,'dd':0.} for m in PAPER_MODES for g in ('ana','elit')},'pending':{},'report':time.time(),'blocked':{}}
        paper_save()

def paper_allowed(regime, profile, category):
    if regime in ('Güçlü','Çok Güçlü'): return True
    return regime == 'Yatay' and (profile == 'ust' or (profile == 'elit' and ('Elit' in category or 'Yıldız' in category)))

def paper_current_regime():
    return PAPER_REGIME if time.time()-PAPER_REGIME_TIME <= 900 else None

def paper_block(regime):
    blocked=PAPER.setdefault('blocked',{})
    key=regime or 'Bilinmiyor/eski veri'
    blocked[key]=blocked.get(key,0)+1

def paper_signal(k):
    if k.get('kayit_tipi')!='telegram' or k.get('mesaj_kapisi') not in ('s49_ust_duzey','v12_kurtarma'): return
    paper_load()
    s=k['symbol']; profile=k.get('s49_profil') or 'v12'; category=k.get('kategori') or ''
    regime=paper_current_regime()
    if not paper_allowed(regime,profile,category):
        paper_block(regime); paper_save(); return
    if s in PAPER['pending']: return
    PAPER['pending'][s]={'time':time.time(),'group':'elit' if profile=='elit' else 'ana','source':profile,'category':category,'regime':regime}
    paper_save()

def paper_clock(t):
    return time.strftime('%d.%m %H:%M', time.gmtime(t+10800))

def paper_tick(ticker):
    paper_load(); now=time.time(); prices={}
    for c in ticker:
        try:
            s=c['pair']; last=float(c['last']); bid=float(c.get('bid') or last); ask=float(c.get('ask') or last)
            if min(last,bid,ask)>0: prices[s]=(last,bid,ask)
        except (ValueError,TypeError,KeyError): continue
    for s,q in list(PAPER['pending'].items()):
        if now-q['time']>300: del PAPER['pending'][s]; continue
        if s not in prices: continue
        regime=paper_current_regime()
        if not paper_allowed(regime,q['source'],q.get('category','')):
            paper_block(regime); del PAPER['pending'][s]; continue
        opened=[]
        for m in PAPER_MODES:
            b=PAPER['books'][m+'_'+q['group']]
            if any(s in PAPER['books'][m+'_'+g]['open'] for g in ('ana','elit')) or len(b['open'])>=4 or b['cash']<20000: b['skipped']+=1; continue
            entry=prices[s][2]*(1+PAPER_SLIP); qty=20000/(entry*(1+PAPER_FEE)); b['cash']-=20000
            b['open'][s]={'entry':entry,'qty':qty,'initial':qty,'time':now,'peak':0.,'proceeds':0.,'half':False,'target':5,'strength':0,'fresh':0,'last':prices[s][1],'source':q['source'],'regime':regime,'category':q.get('category','')}
            opened.append(m)
        del PAPER['pending'][s]
    for key,b in PAPER['books'].items():
        mode=key.split('_')[0]
        for s,p in list(b['open'].items()):
            if s not in prices: continue
            bid=prices[s][1]*(1-PAPER_SLIP); p['last']=bid; r=(bid/p['entry']-1)*100; p['peak']=max(p['peak'],r)
            floor=None; fraction=0.; reason=''
            if mode=='Dinamik':
                strong=now-p['fresh']<=600 and p['strength']>=2
                for hit,protect in ((3,0.5),(5,3),(10,7),(15,11),(20,15),(30,23)):
                    if p['peak']>=hit: floor=protect if floor is None else max(floor,protect)
                if strong and r>=p['target']:
                    p['target']=next((x for x in (7,10,15,20,30,50,100) if x>r),100)
                elif r>=p['target'] or (r>=3 and not strong): fraction=1; reason='hedef/guc'
            elif mode=='Sabit3' and r>=3 or mode=='Sabit5' and r>=5: fraction=1; reason='hedef'
            elif mode=='Parcali':
                if r>=5: fraction=1; reason='hedef5'
                elif r>=3 and not p['half']: fraction=.5; p['half']=True; reason='hedef3'
            if floor is not None and r<=floor: fraction=1; reason='kar koruma'
            if fraction:
                qty=p['qty']*fraction; proceeds=qty*bid*(1-PAPER_FEE); p['qty']-=qty; p['proceeds']+=proceeds; b['cash']+=proceeds
                net_leg=proceeds-qty*20000/p['initial']
                event={'time':now,'price':bid,'qty':qty,'net':net_leg,'reason':reason,'fraction':fraction}
                p.setdefault('sales',[]).append(event)
                if fraction==1:
                    b['closed'].append({'symbol':s,'net':p['proceeds']-20000,'reason':reason,'peak':p['peak'],'time':now,'entry':p['entry'],'exit':bid,'entry_time':p['time'],'sales':p.get('sales',[]),'regime':p.get('regime'),'category':p.get('category'),'source':p.get('source')}); del b['open'][s]
        equity=b['cash']+sum(p['qty']*p['last']*(1-PAPER_FEE) for p in b['open'].values()); b['peak']=max(b['peak'],equity); b['dd']=max(b['dd'],100*(1-equity/b['peak']))
    paper_save()
    if False:  # V61 sade: günlük sanal işlem raporu kapalı
        lines=['📊 S49 V61 SANAL EMİR — 80.000 TL / portföy']
        for key,b in PAPER['books'].items():
            equity=b['cash']+sum(p['qty']*p['last']*(1-PAPER_FEE) for p in b['open'].values()); net=sum(x['net'] for x in b['closed']); wins=sum(x['net']>0 for x in b['closed'])
            lines.append(f"{key}: net {net:+.0f} TL | portföy {equity:.0f} | {wins}/{len(b['closed'])} kazanan | açık {len(b['open'])} | DD %{b['dd']:.1f} | atlanan {b['skipped']}")
        lines.append('Filtrelenen: '+str(PAPER.get('blocked',{})))
        lines.append('\n📋 SON RAPORDAN BERİ İŞLEMLER')
        since=PAPER['report']
        for key,b in PAPER['books'].items():
            for x in b['closed']:
                if x.get('time',0)<=since: continue
                entry=x.get('entry'); exit_price=x.get('exit')
                if entry is None or exit_price is None:
                    lines.append(f"{key} {x.get('symbol')}: net {x['net']:+.2f} TL | eski kayıtta fiyat ayrıntısı yok")
                    continue
                lines.append(f"{key} {x['symbol']} | {x.get('regime') or '—'}\nAlış: {entry:.8g} TL ({paper_clock(x['entry_time']) if x.get('entry_time') else '—'})")
                for sale in x.get('sales',[]):
                    lines.append(f"Satış: {sale['price']:.8g} TL ({paper_clock(sale['time'])}) | net {sale['net']:+.2f} TL | {sale['reason']}")
                if not x.get('sales'): lines.append(f"Satış: {exit_price:.8g} TL ({paper_clock(x['time'])}) | {x.get('reason','—')}")
                lines.append(f"Toplam net: {x['net']:+.2f} TL (%{x['net']/20000*100:+.2f})")
            for sym,p in b['open'].items():
                value=p['qty']*p['last']*(1-PAPER_FEE)+p['proceeds']-20000
                lines.append(f"{key} {sym} | AÇIK | {p.get('regime') or '—'}\nAlış: {p['entry']:.8g} TL ({paper_clock(p['time'])}) | güncel {p['last']:.8g} TL\nTahmini toplam net: {value:+.2f} TL | {(now-p['time'])/3600:.1f} saat")
                for sale in p.get('sales',[]):
                    lines.append(f"Kısmi satış: {sale['price']:.8g} TL ({paper_clock(sale['time'])}) | net {sale['net']:+.2f} TL")
        if telegram_gonder('\n'.join(lines)[:3900]): PAPER['report']=now; paper_save()

def paper_strength(adaylar):
    paper_load(); now=time.time()
    for a in adaylar:
        s=a.get('symbol'); mikro=a.get('mikro') or {}
        score=sum((float(mikro.get('d3',0) or 0)>=.31 and float(mikro.get('d5',0) or 0)>=.32, float(a.get('devam_gucu',0) or 0)>=80, bool(a.get('btc_farki_aciliyor')), bool(a.get('hacim_hizlaniyor'))))
        for b in PAPER['books'].values():
            if s in b['open']: b['open'][s].update(strength=score,fresh=now)
    paper_save()

def paper_safe(fn,*args):
    return  # Sanal emir ve portfoy bildirimi kapali.


# V64: independent entry confirmation; never changes original signal or target.
import threading as _entry_threading
import math as _entry_math
_ENTRY_LOCK = _entry_threading.Lock()
_ENTRY_PENDING = {}
_ENTRY_STEPS = (30, 60, 180, 300)
_ENTRY_LOG = os.getenv("S49_GIRIS_LOG", "s49_giris_takip.jsonl")

def hareket_asamasi(d, mikro=None):
    """Experimental context, only candles available at observation time."""
    try:
        o,h,l,c,t = ([float(x) for x in d[k]] for k in ('o','h','l','c','t'))
        if min(map(len,(o,h,l,c,t))) < 8 or len({len(x) for x in (o,h,l,c,t)}) != 1: return {}
        if not all(_entry_math.isfinite(x) and x>0 for seq in (o,h,l,c,t) for x in seq): return {}
        if any(t[i]-t[i-1] != 3600 for i in range(len(t)-7,len(t))): return {}
        p=c[-1]; peak=max(h[-6:]); low=min(l[-6:]); wick=(h[-1]-max(o[-1],p))/max(h[-1]-l[-1],1e-12)*100
        r1=(p/c[-2]-1)*100; r3=(p/c[-4]-1)*100; r6=(p/c[-7]-1)*100
        dd=(1-p/peak)*100; green=0
        for a,b in zip(reversed(o[:-1]),reversed(c[:-1])):
            if 0.03 <= (b/a-1)*100 <= 1.5: green+=1
            else: break
        m=mikro or {}; mismatch=m.get('d3',0)>0 and m.get('d5',0)<0
        risk=(r1>=5 or r3>=8 or r6>=12) and (dd>=3 or wick>=40 or mismatch)
        return dict(r1=r1,r3=r3,r6=r6,dd=dd,wick=wick,green=green,risk=risk,peak=peak,low=low,mismatch=mismatch)
    except (KeyError,TypeError,ValueError,IndexError,ZeroDivisionError): return {}

def asama_satir(a):
    x=a.get('hareket_asamasi') or {}
    if not x: return '⚪ Hareket aşaması: veri eksik\n'
    return (f"{'⚠️ Geç giriş riski — bekle' if x['risk'] else '🔎 Hareket aşaması (deneysel)'}\n"
            f"1/3/6s: %{x['r1']:+.1f}/%{x['r3']:+.1f}/%{x['r6']:+.1f} | Zirveden: -%{x['dd']:.1f} | Üst fitil: %{x['wick']:.0f}\n")

def giris_kayit(row):
    try:
        with open(_ENTRY_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    except Exception as e:
        print("[GIRIS LOG]", type(e).__name__)

def giris_takibe_al(a):
    try:
        if S49_RAPOR_MODU: return
        sym = a.get("symbol"); price = float(a.get("fiyat", 0))
        if not sym or not _entry_math.isfinite(price) or price <= 0: return
        with _ENTRY_LOCK:
            if sym in _ENTRY_PENDING: return
            _ENTRY_PENDING[sym] = dict(symbol=sym, fiyat=price, start=time.monotonic(), step=0, sent=False, kapisi=a.get("mesaj_kapisi", ""), asama=a.get("hareket_asamasi") or {}, onceki_teyit=None)
    except Exception as e:
        print("[GIRIS KUYRUK]", type(e).__name__)

def giris_karar(m, change):
    if not _entry_math.isfinite(change): return "veri_eksik"
    if not m.get("20") or "iki_dilim" not in m or "derinlik" not in m: return "veri_eksik"
    if change > 2: return "gec_hareket"
    if change < -1: return "geri_cekilme"
    return "teyit" if s49_akis_teyit(m) else "bekle"

def giris_worker():
    while True:
        try:
            with _ENTRY_LOCK:
                jobs = list(_ENTRY_PENDING.values())
            for j in jobs:
                elapsed = time.monotonic() - j["start"]
                if elapsed < _ENTRY_STEPS[j["step"]]: continue
                step = j["step"]
                # If requests ran slowly, do not fabricate missed snapshots.
                while step < 3 and elapsed >= _ENTRY_STEPS[step+1]:
                    giris_kayit(dict(symbol=j["symbol"], saniye=_ENTRY_STEPS[step], durum="olcum_gecikti")); step += 1
                sym = j["symbol"]; price = None; m = {}; change = None
                try:
                    r = requests.get("https://api.btcturk.com/api/v2/ticker", params={"pairSymbol":sym}, timeout=3)
                    r.raise_for_status()
                    price = next(float(x["last"]) for x in r.json()["data"] if x.get("pair")==sym)
                    if not _entry_math.isfinite(price) or price <= 0: raise ValueError("price")
                    change = 100*(price/j["fiyat"]-1)
                    m = s49_akis_olc(dict(symbol=sym, fiyat=price))
                    status = giris_karar(m, change)
                    if j['asama'].get('risk'):
                        if status == 'teyit':
                            prev=j['onceki_teyit']
                            j['onceki_teyit']=price
                            if step < 2 or prev is None or price < prev or change < 0:
                                status='gec_risk_bekle'
                        else: j['onceki_teyit']=None
                except Exception as e:
                    status = "veri_eksik"; print("[GIRIS VERI]", sym, type(e).__name__)
                giris_kayit(dict(symbol=sym, zaman=time.time(), saniye=_ENTRY_STEPS[step], gercek_saniye=round(elapsed,1), ilk_fiyat=j["fiyat"], fiyat=price, degisim=change, durum=status, akis=m, kapisi=j["kapisi"], hareket_asamasi=j["asama"]))
                if status == "teyit" and not j["sent"] and elapsed <= 330:
                    msg = (f"🟢 GİRİŞ TEYİTLENDİ — {sym.removesuffix('TRY')}\n"
                           f"İlk fırsat: {j['fiyat']:.8g} TL | Güncel: {price:.8g} TL\n"
                           f"İlk mesaja göre: %{change:+.2f} | Takip: {round(elapsed)}sn\n"
                           + s49_akis_satir(m) + "Anlık alış baskısı teyitli; hedef garantisi değildir.")
                    j["sent"] = bool(telegram_gonder(msg))
                with _ENTRY_LOCK:
                    if step == 3: _ENTRY_PENDING.pop(sym, None)
                    else: j["step"] = step+1
        except Exception as e:
            print("[GIRIS WORKER]", type(e).__name__)
        time.sleep(1)

# V66: independent experimental candle paths; separate 3h tracking.
_V66_FILE = os.getenv('S49_V66_STATE', 's49_v66_state.json')
try:
    with open(_V66_FILE, encoding='utf-8') as f: _V66 = json.load(f)
    if not isinstance(_V66, dict): _V66 = {}
except (OSError, ValueError): _V66 = {}

def v66_save():
    with open(_V66_FILE+'.tmp','w',encoding='utf-8') as f: json.dump(_V66,f,ensure_ascii=False)
    os.replace(_V66_FILE+'.tmp',_V66_FILE)

def v66_profile(d, p, now):
    try:
        rows = [tuple(map(float,r)) for r in zip(*(d[k] for k in ('t','o','h','l','c','v')))]
        rows = [r for r in rows if r[0]+3600 <= now][-12:]
        if len(rows)<8 or any(not all(_entry_math.isfinite(x) for x in r) or min(r[1:5])<=0 or r[2]<max(r[1],r[4]) or r[3]>min(r[1],r[4]) or r[5]<0 for r in rows): return None
        if any(b[0]-a[0]!=3600 for a,b in zip(rows,rows[1:])) or now-rows[-1][0]>7200 or p<=0: return None
        green=0
        for r in reversed(rows):
            if .03 <= (r[4]/r[1]-1)*100 <= 1.5: green+=1
            else: break
        if 2<=green<=4:
            run=rows[-green:]; base=rows[-green-4:-green]
            rise=(p/run[0][1]-1)*100
            if len(base)==4 and max(r[2] for r in base)/min(r[3] for r in base)<=1.05 and .15<=rise<=3 and p>=run[-1][4]*.998 and run[-1][4]>run[0][1] and sum(r[5] for r in run)/green>=sum(r[5] for r in base)/4:
                return ('erken',rise,green,run[0][0])
    except (KeyError,TypeError,ValueError,IndexError,ZeroDivisionError): pass
    return None

# V68: first forming green hourly candle, independent of fast-scan gate.
_V67_WATCH = {}

def v67_setup(d, now):
    try:
        rows=sorted(tuple(map(float,r)) for r in zip(*(d[k] for k in ('t','o','h','l','c'))))
        hour=int(now//3600)*3600
        rows=[r for r in rows if r[0]<=hour][-24:]
        if len(rows)<10 or rows[-1][0]!=hour: return None
        if any(not all(_entry_math.isfinite(x) and x>0 for x in r) or r[2]<max(r[1],r[4]) or r[3]>min(r[1],r[4]) for r in rows): return None
        if any(b[0]-a[0]!=3600 for a,b in zip(rows,rows[1:])): return None
        closed=rows[:-1]; n=0
        for r in reversed(closed):
            if r[4]<r[1]: n+=1
            else: break
        if n < 5: return None
        red=closed[-n:]; before=closed[:-n]
        if len(before)<4: return None
        # The preceding impulse must be recent, not an unrelated old high.
        peak=max(r[2] for r in before[-2:]); base=min(r[3] for r in before[-6:-2])
        rise=100*(peak/base-1); low=min(r[3] for r in red)
        if rise<8 or 100*(1-low/peak)<7: return None
        return dict(hour=hour, event=red[0][0], n=n, peak=peak, low=min(low,rows[-1][3]), opening=rows[-1][1], rise=rise)
    except (KeyError,TypeError,ValueError,IndexError,ZeroDivisionError): return None

def v67_check(symbol,p,now):
    w=_V67_WATCH.get(symbol)
    if not w or w['hour']!=int(now//3600)*3600 or not _entry_math.isfinite(p) or p<=0: return
    w['low']=min(w['low'],p)
    rebound=100*(p/w['low']-1)
    if p>w['opening']:
        _qrecord(symbol,p,"DÖNÜŞ ADAYI","shadow",dict(rise=w["rise"],red=w["n"],rebound=rebound))
    if p<=w['opening'] or not .3<=rebound<=2: return
    key=symbol+'|toparlanma'; old=_V66.get(key,{})
    if old.get('event')==w['event'] or now-old.get('time',0)<10800: return
    msg=(f'♻️ DÖNÜŞ HAZIRLIĞI — {symbol.removesuffix("TRY")}\n'
         f'Fiyat: {p:.8g} TL | Önceki yükseliş: %{w["rise"]:.2f}\n'
         f'🔴 {w["n"]} saatlik kırmızı mum | Zirveden düşüş: %{100*(1-w["low"]/w["peak"]):.2f}\n'
         f'🟢 İlk yeşil mum oluşuyor | Dipten: %{rebound:+.2f}\n'
         'Erken uyarı — dönüş kesinleşmedi; AL değil.')
    if telegram_gonder(msg):
        _qrecord(symbol,p,"DÖNÜŞ HAZIRLIĞI","live",dict(rise=w["rise"],red=w["n"],rebound=rebound))
        _V66[key]=dict(time=now,event=w['event'],price=p,peak=0,dip=0,targets=[],kind='toparlanma',symbol=symbol,wrong=False)
        v66_save()

def v66_scan(symbol,d,p):
    if S49_RAPOR_MODU: return
    now=time.time(); setup=v67_setup(d,now)
    if setup:
        previous=_V67_WATCH.get(symbol)
        if previous and previous["hour"]==setup["hour"]: setup["low"]=min(setup["low"],previous["low"])
        _V67_WATCH[symbol]=setup
        v67_check(symbol,p,now)
    else: _V67_WATCH.pop(symbol,None)
    x=v66_profile(d,p,now)
    if not x: return
    kind,rise,green,event=x; key=symbol+'|'+kind
    old=_V66.get(key,{})
    if now-old.get('time',0)<10800 or old.get('event')==event: return
    # Minute confirmation: two small green bars or a single strong rebound.
    m=dakika_veri_getir(symbol,20)
    bars=[tuple(map(float,r)) for r in zip(*(m[k] for k in ('t','o','l','c')))]
    bars=[r for r in bars if r[0]+60<=now][-6:]
    if len(bars)<6 or now-bars[-1][0]>120 or any(b[0]-a[0]!=60 for a,b in zip(bars,bars[1:])) or any(not all(_entry_math.isfinite(v) and v>0 for v in r) for r in bars): return
    a,b=bars[-2:]; d3=100*(p/bars[-4][3]-1); d5=100*(p/bars[-6][3]-1)
    small=all(.03<=100*(r[3]/r[1]-1)<=1.2 for r in (a,b)) and b[2]>=a[2]
    fast=kind=='toparlanma' and .35<=100*(b[3]/b[1]-1)<=1.5 and b[2]>=a[2]
    if not (small or fast) or not 0<d3<=2 or not 0<d5<=3 or p<b[3]*.998: return
    title='🌱 ERKEN GÜÇLENME' if kind=='erken' else '♻️ İKİNCİ TOPARLANMA'
    if telegram_gonder(f'{title} — {symbol.removesuffix("TRY")}\nFiyat: {p:.8g} TL\nHareket: %{rise:+.2f} | Saatlik küçük yeşil: {green}\n3dk: %{d3:+.2f} | 5dk: %{d5:+.2f}\nDeneysel teknik aday; giriş garantisi yok.'):
        _qrecord(symbol,p,title,"live",dict(rise=rise,green=green,d3=d3,d5=d5))
        _V66[key]=dict(time=now,event=event,price=p,peak=0,dip=0,targets=[],kind=kind,symbol=symbol,wrong=False); v66_save()

def v66_tick(ticker):
    now=time.time(); prices={r.get('pair'):r.get('last') for r in ticker}; changed=False
    for k in _V66.values():
        if now-k['time']>10800: continue
        try: p=float(prices.get(k['symbol'],0)); g=100*(p/k['price']-1)
        except (TypeError,ValueError,ZeroDivisionError): continue
        if not _entry_math.isfinite(p) or p<=0: continue
        k['peak']=max(k['peak'],g); k['dip']=min(k['dip'],g); changed=True
        if g<=-2.5 and 5 not in k['targets']: k['wrong']=True
        for h in (2,3,5):
            if g>=h and h not in k['targets'] and telegram_gonder(f'🎯 +%{h} HEDEF — {k["symbol"].removesuffix("TRY")} | {"DÖNÜŞ HAZIRLIĞI" if k["kind"]=="toparlanma" else "ERKEN GÜÇLENME"}\nİlk: {k["price"]:.8g} | Güncel: {p:.8g} | %{g:+.2f}'):
                k['targets'].append(h)
    if changed: v66_save()

# V61 sade: başlangıç Telegram bildirimi kapalı.
print("S49 V61 SADE CANLI — raporlar kapalı")



_Q_ENGINE = 'S49'
# Independent quality research; no live gate changes.
import sqlite3 as _qsql, itertools as _qit, math as _qm, threading as _qth
from datetime import datetime as _qdt, timezone as _qtz, timedelta as _qtd
import statistics as _qstats
_Q_LOCK = _qth.RLock()
_Q_LAST = 0
_Q_REG = 'unknown'
_Q_PATH = os.path.join(os.getenv('RAILWAY_VOLUME_MOUNT_PATH') or '.', _Q_ENGINE+'_quality.sqlite')
_Q_BINS = {'kod_kalite':(60,70,76,85),'kod_genel':(65,80),'kod_momentum_blok':(40,50,70),'adx':(20,30,45),'hacim':(2,5,10),'d3':(0,.15,.31,.7),'d5':(0,.32,.5,1),'btc_fark3':(0,1,3),'gec_kalma_getiri':(.5,1,2),'hacim_pulse':(2,5,10),'kirilim_hacim':(3,5,10),'d10':(.12,.3,.75),'hareket':(.35,.75,1.5),'skor':(80,90,100),'islem_baskisi':(.65,.75,.85),'spread':(.15,.25,.35),'derinlik_orani':(1.1,1.5,3),'rel_btc':(0,.25,1),'rel_piyasa':(0,.25,1),'rise':(2,8,15),'green':(2,3,5),'red':(5,6,8),'rebound':(.5,1,2)}
def _qdb():
    c=_qsql.connect(_Q_PATH,timeout=5)
    c.execute('CREATE TABLE IF NOT EXISTS e(id INTEGER PRIMARY KEY,s TEXT,p REAL,t REAL,profile TEXT,kind TEXT,features TEXT,reg TEXT,peak REAL DEFAULT 0,dip REAL DEFAULT 0,hit REAL,stop REAL,last REAL,n INTEGER DEFAULT 0,bad INTEGER DEFAULT 0,done INTEGER DEFAULT 0)')
    c.execute('CREATE INDEX IF NOT EXISTS q_idx ON e(s,profile,kind,t)')
    c.execute('CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY,v TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS market(s TEXT,t INTEGER,p REAL,v REAL,PRIMARY KEY(s,t))')
    c.execute('CREATE INDEX IF NOT EXISTS market_t ON market(t)')
    c.execute('CREATE TABLE IF NOT EXISTS snapshots(s TEXT,t INTEGER,source TEXT,f TEXT,PRIMARY KEY(s,t,source))')
    c.execute('CREATE INDEX IF NOT EXISTS snapshots_t ON snapshots(t)')
    return c

def _qrecord(s,p,profile,kind,features):
    try:
        p=float(p); now=time.time()
        if not s or not _qm.isfinite(p) or p<=0:return
        _qsnap(s,features,"candidate:"+str(profile)+":"+kind)
        f={}
        for k in _Q_BINS:
            v=features.get(k)
            if v is not None and not isinstance(v,bool):
                try:
                    v=float(v)
                    if _qm.isfinite(v):f[k]=v
                except (ValueError,TypeError):pass
        if features.get('hacim_gecerli') is False:f.pop('hacim_pulse',None)
        with _Q_LOCK, _qdb() as c:
            if c.execute('SELECT 1 FROM e WHERE s=? AND profile=? AND kind=? AND t>?',(s,profile,kind,now-10800)).fetchone():return
            c.execute('INSERT INTO e(s,p,t,profile,kind,features,reg) VALUES(?,?,?,?,?,?,?)',(s,p,now,str(profile),kind,json.dumps(f),_Q_REG))
    except Exception as e:print('[quality record]',type(e).__name__)

def _qfeatures(a):
    f=dict(a); f.update(a.get('teknik') or {}); f.update(a.get('mikro') or {})
    for k,v in [('kod_kalite','kod_oneri_kalite'),('kod_genel','kod_oneri_genel_norm'),('kod_momentum_blok','kod_oneri_momentum_blok')]:
        if v in a:f[k]=a[v]
    return f

def _qformula(f):
    out=[]
    for k,v in f.items():
        b=_Q_BINS[k]; i=sum(v>=x for x in b)
        out.append(k+(' < '+str(b[0]) if i==0 else ' ≥ '+str(b[-1]) if i==len(b) else ' '+str(b[i-1])+'–<'+str(b[i])))
    return sorted(out)

def _qrank(rows):
    from collections import defaultdict
    groups=defaultdict(list); base=defaultdict(list)
    for s,t,profile,kind,raw,reg,hit,stop in rows:
        win=hit is not None and (stop is None or hit<stop); loss=stop is not None and not win
        item=(s,t,reg,win,loss); key=(profile,kind);base[key].append(item)
        for n in (1,2,3):
            for combo in _qit.combinations(_qformula(json.loads(raw)),n):groups[key+ (combo,)].append(item)
    good=[];bad=[];shadow=[]
    for (profile,kind,combo),g in groups.items():
        n=len(g); regimes={x[2] for x in g if x[2]!='unknown'}; days={int((x[1]+10800)//86400) for x in g}
        if n<40 or len(regimes)<2 or len(days)<3 or len({x[0] for x in g})<5:continue
        w=sum(x[3] for x in g)/n;l=sum(x[4] for x in g)/n
        # Chronological holdout: require direction to repeat in both halves.
        g=sorted(g,key=lambda x:x[1]); halves=(g[:n//2],g[n//2:]); rates=[sum(x[3] for x in h)/len(h) for h in halves]
        baseline=sum(x[3] for x in base[profile,kind])/len(base[profile,kind])
        label=f'{profile}: '+ ' + '.join(combo)+f' | n={n} +5 %{w*100:.0f} risk %{l*100:.0f}'
        if min(rates)>=.4 and w>=baseline+.08: (good if kind=='live' else shadow).append((w-baseline,n,label))
        if kind=='live' and max(rates)<=.25 and l>=.4 and w<=baseline-.08:bad.append((baseline-w,n,label))
    def pick(a):
        result=[];seen=set()
        for _,_,label in sorted(a,reverse=True):
            key=label.split(' | n=',1)[0]
            if key in seen:continue
            seen.add(key);result.append(label)
            if len(result)==3:break
        return result
    return pick(good),pick(bad),pick(shadow)

def _qearly(rows):
    from collections import defaultdict
    groups=defaultdict(list); bases=defaultdict(list)
    for sym,t,profile,kind,raw,reg,hit,stop in rows:
        win=hit is not None and (stop is None or hit<stop)
        loss=stop is not None and not win
        key=(profile,kind); item=(win,loss); bases[key].append(item)
        f=_qformula(json.loads(raw))
        for n in (1,2,3):
            for combo in _qit.combinations(f,n):groups[key+(combo,)].append(item)
    best=[]; worst=[]; shadow=[]
    for (profile,kind,combo),g in groups.items():
        n=len(g)
        if n<5:continue
        base=bases[profile,kind]; w=sum(x[0] for x in g)/n; risk=sum(x[1] for x in g)/n
        if len(base)==n:continue
        other=(sum(x[0] for x in base)-sum(x[0] for x in g))/(len(base)-n)
        label=f'{profile}: '+ ' + '.join(combo)+f' | n={n} +5 %{w*100:.0f} / diğer %{other*100:.0f} risk %{risk*100:.0f}'
        if w-other>=.1: (best if kind=='live' else shadow).append(((w-other)*n**.5,-len(combo),label))
        if kind=='live' and other-w>=.1 and risk>=.3:worst.append(((other-w)*n**.5,-len(combo),label))
    return [[x[2] for x in sorted(a,reverse=True)[:2]] for a in (best,worst,shadow)]

def _qmarket_line(c,s,now):
    rr=c.execute('SELECT t,p,v FROM market WHERE s=? AND t>=? ORDER BY t',(s,now-86400)).fetchall()
    if len(rr)<16:return 'piyasa geçmişi yetersiz'
    # First observed 5% move from a preceding rolling 60-minute low.
    for j,(t,p,v) in enumerate(rr):
        prior=[(i,x) for i,x in enumerate(rr[max(0,j-65):j],max(0,j-65)) if 0<t-x[0]<=3600]
        if not prior:continue
        i,(bt,bp,bv)=min(prior,key=lambda x:x[1][1])
        if p/bp<1.05:continue
        def mom(minutes):
            candidates=[x for x in rr[max(0,i-65):i] if minutes*60<=bt-x[0]<=minutes*60+120]
            return f'{100*(bp/candidates[-1][1]-1):+.1f}' if candidates else '?'
        stamp=_qdt.fromtimestamp(bt,_qtz(_qtd(hours=3))).strftime('%H:%M')
        return f'{stamp} {bp:.7g}→{p:.7g}; dip öncesi 3/5/15dk %{mom(3)}/{mom(5)}/{mom(15)} | {_qpre(c,s,bt)}'
    return 'izlenen sürede 60dk içinde +5 yok'

def _qtick(ticker):
    global _Q_LAST,_Q_REG
    now=time.time()
    if now-_Q_LAST<8:return
    _Q_LAST=now
    try:
        prices={}; volumes={}; moves=[]; top=[]
        for r in ticker:
            try:
                s=r['pair'];p=float(r['last'])
                if not s.endswith('TRY') or not _qm.isfinite(p) or p<=0:continue
                prices[s]=p
                try: volumes[s]=float(r.get('volume',0) or 0)
                except (ValueError,TypeError): volumes[s]=0
                o=float(r.get('open',0) or 0)
                if o>0:top.append((100*(p/o-1),s))
            except (ValueError,TypeError,KeyError):continue
        if top:
            med=_qstats.median(x[0] for x in top);_Q_REG='strong' if med>1 else 'weak' if med<-1 else 'flat'
        day=_qdt.fromtimestamp(now,_qtz(_qtd(hours=3)))
        with _Q_LOCK, _qdb() as c:
            minute=int(now//60)*60
            c.executemany('INSERT OR IGNORE INTO market VALUES(?,?,?,?)',((s,minute,p,volumes.get(s,0)) for s,p in prices.items()))
            if not c.execute("SELECT 1 FROM snapshots WHERE t=? AND source='ticker' LIMIT 1",(minute,)).fetchone():
                _qhistory(c,prices,volumes,now)
            c.execute('DELETE FROM market WHERE t<?',(now-2*86400,))
            for i,s,p,t,peak,dip,hit,stop,last,n,bad in c.execute('SELECT id,s,p,t,peak,dip,hit,stop,last,n,bad FROM e WHERE done=0').fetchall():
                if now-t>10800:
                    c.execute('UPDATE e SET done=? WHERE id=?',(1 if not bad and n>=30 and last and last-t>=10500 else 2,i));continue
                if s not in prices:continue
                g=100*(prices[s]/p-1);gap=now-(last or t)
                c.execute('UPDATE e SET peak=?,dip=?,hit=?,stop=?,last=?,n=n+1,bad=? WHERE id=?',(max(peak,g),min(dip,g),hit or (now if g>=5 else None),stop or (now if g<=-2.5 else None),now,int(bool(bad or gap>300)),i))
            c.execute('DELETE FROM e WHERE t<?',(now-30*86400,))
            if day.hour<21 or c.execute('SELECT 1 FROM meta WHERE k=?',('report:'+day.date().isoformat(),)).fetchone():return
            rows=c.execute('SELECT s,t,profile,kind,features,reg,hit,stop FROM e WHERE done=1').fetchall()
            good,bad,shadow=_qrank(rows)
            lines=['🧠 '+_Q_ENGINE+' KRİTER ÖĞRENME | 30 gün / 3 saat',f'Tamamlanan: {len(rows)} | otomatik eleme kapalı']
            for title,items in [('🟢 Korunacak',good),('🔴 Eleme adayı',bad),('🟡 Gölge keşif',shadow)]:lines.append(title);lines.extend(items or ['Yeterli doğrulanmış örnek yok'])
            for title,items in zip(('Ön öğrenme +','Ön risk','Ön gölge'),_qearly(rows)):
                if items:lines.append(title+' (kesin değil)');lines.extend(items)
            missed=[];caught=0
            for gain,s in sorted(top,reverse=True)[:10]:
                if gain<=0:continue
                rr=c.execute('SELECT kind,profile,hit,stop,p,peak,dip,done,t FROM e WHERE s=? AND t>? ORDER BY t',(s,now-86400)).fetchall()
                if any(k=='live' and h is not None and (st is None or h<st) for k,pr,h,st,*rest in rr):caught+=1
                else:
                    detail=''
                    if rr:
                        k,pr,h,st,p,pk,dp,done,t=rr[0]
                        detail=f'{k} {pr} @{p:.7g} tepe/dip {pk:+.1f}/{dp:+.1f}'+(' (eksik)' if done!=1 else '')
                    else:detail='aday yok'
                    missed.append(s[:-3]+f' +%{gain:.1f} '+detail+' | '+_qmarket_line(c,s,now))
            lines.append(f'24s ticker liderleri: temiz +5={caught}; diğer: '+'\n'.join(missed))
        if telegram_gonder('\n'.join(lines)):
            with _Q_LOCK,_qdb() as c:c.execute('INSERT OR REPLACE INTO meta VALUES(?,?)',('report:'+day.date().isoformat(),'1'))
    except Exception as e:print('[quality tick]',type(e).__name__,str(e)[:150])

_entry_threading.Thread(target=giris_worker, daemon=True, name="s49-giris").start()

# Passive discovery: independent worker, no extra requests on the signal thread.
import queue as _qq
_Q_QUEUE=_qq.Queue(maxsize=512)
_Q_PENDING=set()
_Q_WORKER=None
_Q_LAST_SCAN={}
def _qsnap(s, data, source):
    if not s or not isinstance(data,dict):return
    f={k:v for k,v in data.items() if isinstance(v,(int,float,str,bool)) and (not isinstance(v,float) or _qm.isfinite(v))}
    if not f:return
    try:_Q_QUEUE.put_nowait((s,time.time(),source,f))
    except _qq.Full:pass

def _qworker():
    while True:
        s,t,source,f=_Q_QUEUE.get()
        try:
            with _qdb() as c:
                c.execute('INSERT OR REPLACE INTO snapshots VALUES(?,?,?,?)',(s,int(t//60)*60,source,json.dumps(f,ensure_ascii=False)))
        except Exception as e:print('[snapshot]',type(e).__name__)
        finally:_Q_QUEUE.task_done()

def _qstart():
    global _Q_WORKER
    if _Q_WORKER is None:
        _Q_WORKER=_qth.Thread(target=_qworker,daemon=True);_Q_WORKER.start()

def _qwrap(name,source):
    original=globals().get(name)
    if not callable(original):return
    def wrapped(*args,**kwargs):
        result=original(*args,**kwargs)
        try:
            a=args[0] if args else kwargs.get('symbol',kwargs.get('aday'))
            if isinstance(a,dict):
                f=_qfeatures(a);f.update(result if isinstance(result,dict) else {});_qsnap(a.get('symbol'),f,source)
            elif isinstance(a,str) and isinstance(result,dict):_qsnap(a,result,source)
        except Exception:pass
        return result
    globals()[name]=wrapped

def _qhistory(c,prices,volumes,now):
    # Ticker volume is rolling 24h volume, not executed flow.
    old={}
    for minutes in (3,5,15,30,60):
        target=int(now//60)*60-minutes*60
        old[minutes]=dict(c.execute('SELECT s,p FROM market WHERE t=?',(target,)))
    moves={m:{s:100*(p/old[m][s]-1) for s,p in prices.items() if old[m].get(s,0)>0} for m in old}
    med={m:_qstats.median(v.values()) if v else None for m,v in moves.items()}
    minute=int(now//60)*60
    records=[]
    for s,p in prices.items():
        f={'price':p,'volume24':volumes.get(s)}
        for m,v in moves.items():
            if s not in v:continue
            f['mom'+str(m)]=v[s]
            if 'BTCTRY' in v:f['btc_rel'+str(m)]=v[s]-v['BTCTRY']
            if med[m] is not None:f['market_rel'+str(m)]=v[s]-med[m]
        records.append((s,minute,'ticker',json.dumps(f)))
    c.executemany('INSERT OR IGNORE INTO snapshots VALUES(?,?,?,?)',records)
    c.execute('DELETE FROM snapshots WHERE t<?',(now-7*86400,))

def _qpre(c,s,bt):
    out=[]
    for m in (5,15,30,60):
        target=bt-m*60
        rows=c.execute('SELECT source,t,f FROM snapshots WHERE s=? AND t<=? AND t>=? ORDER BY t DESC',(s,target,target-300)).fetchall()
        f={};seen=set()
        for source,t,raw in rows:
            if source in seen:continue
            seen.add(source);f.update(json.loads(raw))
        if not f:continue
        vals=[]
        for k in ('mom5','btc_rel5','adx','rsi','macd_hist','hacim_pulse','spread','islem_baskisi','derinlik_orani','karar'):
            if k in f:vals.append(k+'='+ (format(f[k],'.2g') if isinstance(f[k],(float,int)) else str(f[k])[:18]))
        if vals:out.append(str(m)+'dk '+','.join(vals))
    return ' / '.join(out) or 'ön veri yok'


_qstart()
for _qn,_qs in [("teknik_analiz_hesapla","technical"),("mikro_ivme_hesapla","micro"),("h_karar_hesapla","decision"),("_birikim_orderbook_ozet","book")]:
    _qwrap(_qn,_qs)

while True:
    try:
        print()
        print("AI COIN ASSISTANT - CORE")
        print("--------------------------------")

        btc_d = btc_degisimleri()
        btc = btc_d.get("3s", 0)

        tarama_sayaci += 1
        tam_tarama = (tarama_sayaci == 1 or tarama_sayaci % TAM_TARAMA_DONGUSU == 0)

        if tam_tarama:
            print("Tarama modu: TAM PIYASA TARAMASI")
        else:
            print("Tarama modu: HIZLI HAREKET TARAMASI")

        ticker_response = requests.get(
            "https://api.btcturk.com/api/v2/ticker",
            timeout=10
        )
        ticker_response.raise_for_status()
        ticker = ticker_response.json().get("data", [])

        # Mevcut ticker cevabını öğrenme katmanında da kullan; ekstra API isteği yok.
        al_ogrenme_guncelle(ticker)
        try: v66_tick(ticker)
        except Exception as e: print("[V66 takip]", type(e).__name__)
        kesif_gozlem_guncelle(ticker)
        uzun_kesif_guncelle(ticker)
        # V24: Rejim/seçicilik öğrenmesi sürer; günlük Telegram raporu kapalıdır.

        ticker_fiyat_haritasi = {}
        for _coin in ticker:
            try:
                _sym = _coin.get("pair", "")
                _f = float(_coin.get("last", 0) or 0)
                if _sym and _f > 0:
                    ticker_fiyat_haritasi[_sym] = _f
            except Exception:
                pass

        # Önceki ara durum mesajlarının 3/6 saatlik sonucunu her taramada güncelle.
        # Bu ölçüm canlı AL seçimine hiçbir değer döndürmez.
        piyasa_ara_olcum_guncelle(ticker_fiyat_haritasi)

        piyasa_fiyatlari = {}
        piyasa_degisim1leri = []
        piyasa_degisim3leri = []
        piyasa_degisim24leri = []
        adaylar = []
        uzun_piyasa_adaylari = []

        for coin in ticker:
            try:
                symbol = coin.get("pair", "")

                if not symbol.endswith("TRY"):
                    continue
                if symbol == "BTCTRY":
                    continue
                if stable_coin_mi(symbol):
                    continue
                if len(symbol) > 15:
                    continue

                # 1 dakikalık hızlı ön tarama:
                # Ticker fiyatını önceki dakikayla karşılaştır.
                try:
                    ticker_fiyat = float(coin.get("last", 0) or 0)
                except (TypeError, ValueError):
                    ticker_fiyat = 0

                if not S49_RAPOR_MODU:
                    try: v67_check(symbol,ticker_fiyat,time.time())
                    except Exception as e: print("[V68 dönüş]", symbol, type(e).__name__)

                onceki_fiyat = son_fiyatlar.get(symbol)
                hizli_degisim = 0.0
                hizli_degisim3 = 0.0
                hizli_degisim5 = 0.0

                if ticker_fiyat > 0 and onceki_fiyat and onceki_fiyat > 0:
                    hizli_degisim = ((ticker_fiyat - onceki_fiyat) / onceki_fiyat) * 100

                # Sadece ticker verisiyle 3-5 dakikalik basamakli hizlanmayi izle.
                # Ek BTCTurk mum istegi yok; API yukunu artirmaz.
                gecmis = son_ticker_gecmisi.setdefault(symbol, [])
                if ticker_fiyat > 0:
                    gecmis.append(ticker_fiyat)
                    if len(gecmis) > TICKER_GECMIS_UZUNLUK:
                        del gecmis[:-TICKER_GECMIS_UZUNLUK]

                    if len(gecmis) >= 4 and gecmis[-4] > 0:
                        hizli_degisim3 = ((ticker_fiyat - gecmis[-4]) / gecmis[-4]) * 100
                    if len(gecmis) >= 6 and gecmis[-6] > 0:
                        hizli_degisim5 = ((ticker_fiyat - gecmis[-6]) / gecmis[-6]) * 100

                    son_fiyatlar[symbol] = ticker_fiyat

                # 5 dakikalık tam taramalar arasında:
                # - %0.40+ hızlı hareket eden coinler,
                # - veya Çoklu Güç Havuzu'nda bulunan coinler
                # derin analiz edilir.
                simdi = time.time()
                izleme_bitis = guc_izleme_havuzu.get(symbol, 0)
                havuzda = izleme_bitis > simdi

                if izleme_bitis and not havuzda:
                    guc_izleme_havuzu.pop(symbol, None)

                # Fast Scan V2:
                # Tek dakikada %0.40 yapmasa bile 3 dk +%0.75 veya 5 dk +%1.10
                # basamakli hizlanan coin derin incelemeye girer. TT tipi hareketleri kacirmamak icin.
                ticker_basamak_hizli = (hizli_degisim3 >= 0.75 or hizli_degisim5 >= 1.10)
                ticker_v_yapi = _v_yapisi_hesapla(gecmis, None, TICKER_GECMIS_UZUNLUK)
                ticker_v_adayi = bool(ticker_v_yapi.get("v_adayi"))

                if (
                    not tam_tarama
                    and abs(hizli_degisim) < HIZLI_HAREKET_ESIGI
                    and not ticker_basamak_hizli
                    and not ticker_v_adayi
                    and not havuzda
                ):
                    continue

                if not tam_tarama:
                    if ticker_v_adayi:
                        kaynak = "VON"
                    elif havuzda and abs(hizli_degisim) < HIZLI_HAREKET_ESIGI and not ticker_basamak_hizli:
                        kaynak = "HAVUZ"
                    elif ticker_basamak_hizli and abs(hizli_degisim) < HIZLI_HAREKET_ESIGI:
                        kaynak = "HIZLI3"
                    else:
                        kaynak = "HIZLI"
                    print(
                        f"[{kaynak}] {symbol} | 1dk: %{hizli_degisim:.2f} | "
                        f"3dk: %{hizli_degisim3:.2f} | 5dk: %{hizli_degisim5:.2f}"
                    )

                d = veri_getir(symbol, 24)
                try: v66_scan(symbol,d,ticker_fiyat)
                except Exception as e: print("[V66 aday]", symbol, type(e).__name__)
                o = d.get("o", [])
                h = d.get("h", [])
                c = d.get("c", [])
                v = d.get("v", [])

                if min(len(o), len(h), len(c), len(v)) < 24:
                    continue

                fiyat = c[-1]
                if not fiyat or not c[-2] or not c[-4] or not c[-24]:
                    continue

                degisim1 = ((c[-1] - c[-2]) / c[-2]) * 100
                degisim3 = ((c[-1] - c[-4]) / c[-4]) * 100
                degisim24 = ((c[-1] - c[-24]) / c[-24]) * 100

                piyasa_fiyatlari[symbol] = fiyat
                piyasa_degisim1leri.append(degisim1)
                piyasa_degisim3leri.append(degisim3)
                piyasa_degisim24leri.append(degisim24)

                # Mikro veri artık tüm piyasada çağrılmaz.
                # Önce saatlik/Radar motoru adayları daraltır; 1-3-5-10 dk veri yalnız teknik havuza kalanlarda çekilir.
                mikro = {}
                mikro_skor = 0.0

                son_hacim = v[-1]
                ort_hacim = sum(v[-6:-1]) / 5
                if ort_hacim <= 0:
                    continue

                hacim_kat = son_hacim / ort_hacim

                btc_guc_skoru, btc_fark1, btc_fark3, btc_fark24 = btc_gucu_v2_hesapla(
                    degisim1, degisim3, degisim24, btc_d
                )

                btcden_guclu = btc_guc_skoru >= 4 and btc_fark3 >= 0.5
                son_mum_yesil = c[-1] > o[-1]
                zirve_yakin = fiyat > max(h[-12:-1]) * 0.995
                yeni_zirve = fiyat >= max(h[-24:-1])
                satis_baskisi = son_hacim > ort_hacim * 5 and degisim1 < 0
                haber_skoru = haber_puani(symbol)

                hacim_skoru = min(hacim_kat * 2, 10)
                momentum_skoru = max(0, degisim3 * 2)
                mum_skoru = 1 if son_mum_yesil else 0
                zirve_skoru = 1 if zirve_yakin else 0

                genel_skor = (
                    hacim_skoru * 0.50
                    + momentum_skoru * 0.20
                    + btc_guc_skoru * 0.15
                    + haber_skoru * 0.20
                    + mum_skoru
                    + zirve_skoru
                )

                kalite_skoru = (
                    hacim_skoru * 0.55
                    + momentum_skoru * 0.30
                    + btc_guc_skoru * 0.15
                    + mum_skoru
                    + zirve_skoru
                )

                if hacim_kat >= 5:
                    genel_skor += 4
                if hacim_kat >= 8:
                    genel_skor += 6

                if haber_skoru >= 15:
                    genel_skor += 4
                if haber_skoru > 0 and hacim_kat > 3:
                    genel_skor += 5

                if degisim24 > 10:
                    genel_skor -= 4
                if degisim3 > 7:
                    genel_skor -= 4
                if degisim1 > 4:
                    genel_skor -= 4
                if degisim24 > 0 and degisim3 > degisim24 * 0.85:
                    genel_skor -= 2
                if degisim3 > 0 and degisim1 > degisim3 * 0.65:
                    genel_skor -= 2
                if hacim_kat > 7 and degisim3 > 6:
                    genel_skor -= 3
                if satis_baskisi:
                    genel_skor -= 5

                if btc_fark3 >= 4:
                    genel_skor += 2
                elif btc_fark3 >= 2:
                    genel_skor += 1

                lider_skoru = lider_skoru_hesapla(
                    hacim_kat, degisim1, degisim3, degisim24,
                    btc_fark1, btc_fark3, btc_fark24,
                    zirve_yakin, yeni_zirve
                )

                if lider_skoru >= 7:
                    genel_skor += 2
                elif lider_skoru >= 5:
                    genel_skor += 1

                if zirve_yakin or yeni_zirve:
                    genel_skor += 1

                radar_skoru = guc_skoru_hesapla(
                    hacim_kat, degisim1, degisim3, degisim24,
                    btc_guc_skoru, lider_skoru, haber_skoru,
                    satis_baskisi, btc_fark3, zirve_yakin, yeni_zirve
                )

                # --------------------------------------------------
                # Early Capture V1 + gerçek Coin Radar alarm kapıları
                # --------------------------------------------------
                onceki = onceki_tarama.get(symbol)

                hacim_hizlaniyor = False
                momentum_hizlaniyor = False
                btc_farki_aciliyor = False
                lider_gucleniyor = False

                if onceki:
                    eski_hacim = onceki.get("hacim", hacim_kat)
                    eski_degisim3 = onceki.get("degisim3", degisim3)
                    eski_btc_fark3 = onceki.get("btc_fark3", btc_fark3)
                    eski_lider = onceki.get("lider_skoru", lider_skoru)

                    hacim_hizlaniyor = (
                        eski_hacim > 0
                        and hacim_kat >= eski_hacim * 1.25
                        and hacim_kat - eski_hacim >= 0.8
                    )
                    momentum_hizlaniyor = degisim3 - eski_degisim3 >= 0.45
                    btc_farki_aciliyor = btc_fark3 - eski_btc_fark3 >= 0.35
                    lider_gucleniyor = lider_skoru - eski_lider >= 1

                onceki_tarama[symbol] = {
                    "hacim": hacim_kat,
                    "degisim3": degisim3,
                    "btc_fark3": btc_fark3,
                    "lider_skoru": lider_skoru,
                    "zaman": time.time()
                }

                # Dinamik hareket teyitleri:
                # Bunlar RED/ATM tipi "nedenleri dolu" sinyallerin hareket tarafını oluşturur.
                dinamik_teyit_sayisi = sum([
                    bool(hacim_hizlaniyor),
                    bool(momentum_hizlaniyor),
                    bool(btc_farki_aciliyor),
                    bool(lider_gucleniyor),
                ])

                # V20/V21 Göreceli Lider ön alarmı:
                # RLC gibi piyasa/BTC gerilerken sakin pozitif kalan coinler düşük
                # mutlak hacim ve hareket nedeniyle klasik havuz dışında kalmasın.
                # Piyasa karşılaştırmasında son tam tarama medyanı kullanılır.
                goreceli_btc60_on = degisim1 - float(btc_d.get("1s", 0) or 0)
                goreceli_piyasa60_on = degisim1 - float(SON_PIYASA_MEDYAN_60 or 0)
                goreceli_on_alarm = (
                    not satis_baskisi
                    and GORECELI_LIDER_MIN_HACIM <= hacim_kat <= 8.0
                    and 0 < degisim1 <= 6.0
                    and 0 < degisim3 <= 10.0
                    and degisim24 <= 30.0
                    and radar_skoru >= 45.0
                    and goreceli_btc60_on >= GORECELI_LIDER_MIN_BTC_60
                    and goreceli_piyasa60_on >= GORECELI_LIDER_MIN_PIYASA_60
                )

                # Mevcut Early yolu korunuyor; sadece 3s üst sınırı 3'ten 5'e açıldı.
                # Böylece güçlenmeye devam eden coin Early ile Roket arasında boşluğa düşmez.
                erken_aday = (
                    2.5 <= hacim_kat < 8
                    and 0.5 <= degisim3 < 5
                    and degisim1 > 0
                    and btc_guc_skoru >= 3
                    and btc_fark3 >= 0
                    and radar_skoru >= 45
                    and kalite_skoru >= 6
                    and not satis_baskisi
                    and (
                        (hacim_hizlaniyor and momentum_hizlaniyor)
                        or (momentum_hizlaniyor and btc_farki_aciliyor)
                        or (hacim_hizlaniyor and lider_gucleniyor)
                    )
                )

                # ENA tipi basamaklı güçlenme:
                # Bir anda %0.40 sıçramasa bile 3s momentumunu koruyan,
                # hacmi canlı, BTC'ye göre zayıflamayan ve liderliği oluşan coinleri izler.
                basamakli_trend = False
                if onceki:
                    eski_degisim3 = onceki.get("degisim3", degisim3)
                    eski_hacim = onceki.get("hacim", hacim_kat)
                    basamakli_trend = (
                        1.0 <= degisim3 <= 10
                        and degisim1 > 0
                        and hacim_kat >= 1.8
                        and hacim_kat >= eski_hacim * 0.90
                        and degisim3 >= eski_degisim3 - 0.15
                        and btc_fark3 >= 0
                        and lider_skoru >= 4
                        and not satis_baskisi
                    )

                # Çoklu Güç Havuzu adayı:
                # Radar kategorisine girmese bile en az 2 dinamik teyidi olan
                # veya basamaklı trendi koruyan coin teknik motora alınır.
                guc_havuzu_adayi = (
                    not satis_baskisi
                    and radar_skoru >= 40
                    and kalite_skoru >= 5
                    and 0.5 <= degisim3 <= 10
                    and degisim1 > -0.5
                    and hacim_kat >= 1.8
                    and btc_fark3 >= -0.5
                    and (
                        (
                            dinamik_teyit_sayisi >= 2
                            and (hacim_hizlaniyor or momentum_hizlaniyor)
                        )
                        or basamakli_trend
                    )
                )

                # Mikro Ön Alarm V2:
                # Coin henüz klasik Radar / Güç Havuzu kapısına girmemiş olsa bile
                # ticker'da belirgin hızlanma gösteriyorsa yalnız o coin için 1-3-5-10 dk
                # mikro analiz açılır. Böylece bütün piyasaya 1 dk mum isteği atılmadan
                # LAYER tipi yeni başlayan patlamalar daha erken incelenebilir.
                mikro_on_alarm = (
                    not satis_baskisi
                    and degisim3 <= 10
                    and degisim1 <= 6
                    and (
                        # Ani tek-dakika hizlanma
                        (hizli_degisim >= 0.25 and hacim_kat >= 1.15 and btc_fark3 >= -1.0)
                        # TT tipi basamakli hareket: tek mum patlamasi olmadan 3-5 dk birikimli ivme
                        or (
                            (hizli_degisim3 >= 0.70 or hizli_degisim5 >= 1.05)
                            and hacim_kat >= 1.15
                            and degisim1 >= -0.25
                            and btc_fark3 >= -1.0
                        )
                        # Saatlik motor da yeni guclenmeye baslamissa
                        or (
                            0.70 <= degisim1 <= 4.5
                            and 0.40 <= degisim3 <= 7.0
                            and hacim_kat >= 1.50
                            and btc_fark3 >= -0.8
                        )
                        # Mum saymadan ticker tepe-dip-toparlanma ön alarmı
                        or (
                            ticker_v_adayi
                            and hacim_kat >= 0.90
                            and btc_fark3 >= -1.0
                        )
                    )
                )

                mikro_aday = False

                if erken_aday or guc_havuzu_adayi or mikro_on_alarm or goreceli_on_alarm:
                    guc_izleme_havuzu[symbol] = time.time() + GUC_IZLEME_SURESI

                yildiz_adayi = (
                    radar_skoru >= 88
                    and lider_skoru >= 7
                    and btc_guc_skoru >= 7
                    and kalite_skoru >= 14
                    and hacim_kat >= 5
                    and degisim1 > 1
                    and degisim3 >= 4
                    and zirve_yakin
                )

                elit_adayi = (
                    radar_skoru >= 74
                    and lider_skoru >= 5
                    and btc_guc_skoru >= 5
                    and kalite_skoru >= 10
                    and hacim_kat >= 8
                    and degisim1 > 0
                    and degisim3 >= 3
                    and btcden_guclu
                )

                trader_adayi = (
                    radar_skoru >= 55
                    and hacim_kat >= 15
                    and btcden_guclu
                    and btc_guc_skoru >= 4
                    and degisim3 >= 6
                )

                roket_adayi = (
                    radar_skoru >= 62
                    and kalite_skoru >= 8
                    and hacim_kat >= 5
                    and degisim1 > 0
                    and degisim3 >= 1.5
                    and not (hacim_kat >= 10 and degisim3 < 4 and lider_skoru < 7)
                    and btcden_guclu
                    and btc_guc_skoru >= 4
                    and (haber_skoru > 0 or lider_skoru >= 5)
                )

                orijinal_s49_aday = (
                    erken_aday
                    or guc_havuzu_adayi
                    or yildiz_adayi
                    or elit_adayi
                    or trader_adayi
                    or roket_adayi
                )
                # Göreceli Lider yalnız teknik/gölge ölçüm havuzunu genişletir.
                # Tek başına Telegram mesajı açamaz.
                assistant_ana_aday = orijinal_s49_aday or goreceli_on_alarm

                # V19: Tam piyasa taramasında yalnız S49 adaylarını değil, bütün
                # uygun TRY coinlerini 48 saatlik uzun trend gölge motoruna ver.
                # Kayıt 12 saatlik örnekleme korumasıyla açılır; burada AL üretilmez.
                if tam_tarama:
                    _pozitif12 = sum(1 for _i in range(max(0, len(c) - 12), len(c)) if c[_i] > o[_i])
                    _pozitif12_oran = _pozitif12 / min(12, len(c)) * 100.0 if c else 0.0
                    _saatlik_getiriler = [
                        ((c[_i] / c[_i - 1]) - 1.0) * 100.0
                        for _i in range(max(1, len(c) - 12), len(c))
                        if c[_i - 1]
                    ]
                    _maks_saatlik = max(_saatlik_getiriler) if _saatlik_getiriler else 0.0
                    _momentum6 = ((c[-1] / c[-7]) - 1.0) * 100.0 if len(c) >= 7 and c[-7] else 0.0
                    _zirve_uzaklik12 = ((fiyat / max(h[-12:])) - 1.0) * 100.0 if h[-12:] and max(h[-12:]) else 0.0
                    _tek_saat_payi = (_maks_saatlik / degisim24 * 100.0) if degisim24 > 0.1 and _maks_saatlik > 0 else 0.0
                    uzun_piyasa_adaylari.append({
                        "symbol": symbol,
                        "fiyat": fiyat,
                        "radar_skoru": radar_skoru,
                        "genel_skor": round(genel_skor, 2),
                        "kalite_skoru": round(kalite_skoru, 2),
                        "hacim": round(hacim_kat, 2),
                        "degisim1": round(degisim1, 2),
                        "degisim3": round(degisim3, 2),
                        "degisim24": round(degisim24, 2),
                        "btc_fark3": round(btc_fark3, 2),
                        "btc_guc_skoru": btc_guc_skoru,
                        "lider_skoru": round(lider_skoru, 2),
                        "hacim_hizlaniyor": hacim_hizlaniyor,
                        "momentum_hizlaniyor": momentum_hizlaniyor,
                        "btc_farki_aciliyor": btc_farki_aciliyor,
                        "lider_gucleniyor": lider_gucleniyor,
                        "basamakli_trend": basamakli_trend,
                        "zirve_yakin": zirve_yakin,
                        "yeni_zirve": yeni_zirve,
                        "satis_baskisi": satis_baskisi,
                        "pozitif12_oran": round(_pozitif12_oran, 1),
                        "momentum6": round(_momentum6, 2),
                        "maks_saatlik": round(_maks_saatlik, 2),
                        "tek_saat_payi": round(_tek_saat_payi, 1),
                        "zirve_uzaklik12": round(_zirve_uzaklik12, 2),
                        "assistant_ana_aday": assistant_ana_aday,
                        "orijinal_s49_aday": orijinal_s49_aday,
                        "mikro_on_alarm": mikro_on_alarm,
                    })

                # Klasik aday değilse bile Mikro Ön Alarm teknik ön havuza sokabilir.
                # Asıl adaylık biraz aşağıda gerçek 1-3-5-10 dk verisiyle doğrulanır.
                if not assistant_ana_aday and not mikro_on_alarm:
                    continue

                if yildiz_adayi:
                    radar_kategori = "⭐ Yıldız"
                elif elit_adayi:
                    radar_kategori = "🔥 Elit Roket"
                elif trader_adayi:
                    radar_kategori = "📊 Trader Hacim"
                elif roket_adayi:
                    radar_kategori = "🚀 Roket Adayı"
                elif goreceli_on_alarm:
                    radar_kategori = "🎯 Göreceli Lider"
                elif erken_aday:
                    radar_kategori = "🌱 Erken Aday"
                else:
                    radar_kategori = "⚡ Güçleniyor"

                adaylar.append({
                    "symbol": symbol,
                    "fiyat": fiyat,
                    "radar_skoru": radar_skoru,
                    "radar_kategori": radar_kategori,
                    "orijinal_erken_aday": erken_aday,
                    "erken_aday": erken_aday,
                    "assistant_ana_aday": assistant_ana_aday,
                    "orijinal_s49_aday": orijinal_s49_aday,
                    "mikro_on_alarm": mikro_on_alarm,
                    "goreceli_on_alarm": goreceli_on_alarm,
                    "goreceli_btc60_on": round(goreceli_btc60_on, 2),
                    "goreceli_piyasa60_on": round(goreceli_piyasa60_on, 2),
                    "ticker_v_adayi": ticker_v_adayi,
                    "hizli_degisim1": round(hizli_degisim, 3),
                    "hizli_degisim3": round(hizli_degisim3, 3),
                    "hizli_degisim5": round(hizli_degisim5, 3),
                    "mikro_aday": mikro_aday,
                    "mikro": mikro,
                    "hareket_asamasi": hareket_asamasi(d, mikro),
                    "guc_havuzu_adayi": guc_havuzu_adayi,
                    "basamakli_trend": basamakli_trend,
                    "dinamik_teyit_sayisi": dinamik_teyit_sayisi,
                    "hacim_hizlaniyor": hacim_hizlaniyor,
                    "momentum_hizlaniyor": momentum_hizlaniyor,
                    "btc_farki_aciliyor": btc_farki_aciliyor,
                    "lider_gucleniyor": lider_gucleniyor,
                    "genel_skor": round(genel_skor, 2),
                    "kalite_skoru": round(kalite_skoru, 2),
                    "hacim": round(hacim_kat, 2),
                    "degisim1": round(degisim1, 2),
                    "degisim3": round(degisim3, 2),
                    "degisim24": round(degisim24, 2),
                    "btcden_guclu": btcden_guclu,
                    "btc_fark3": round(btc_fark3, 2),
                    "btc_guc_skoru": btc_guc_skoru,
                    "lider_skoru": round(lider_skoru, 2),
                    "haber_skoru": haber_skoru,
                    "zirve_yakin": zirve_yakin,
                    "yeni_zirve": yeni_zirve
                })

            except Exception as e:
                print(f"Coin hata ({coin.get('pair', '?')}):", e)

        if tam_tarama and uzun_piyasa_adaylari:
            _uzun_medyan1 = statistics.median(piyasa_degisim1leri) if piyasa_degisim1leri else 0.0
            _uzun_medyan3 = statistics.median(piyasa_degisim3leri) if piyasa_degisim3leri else 0.0
            uzun_kesif_toplu_baslat(uzun_piyasa_adaylari, btc_d, _uzun_medyan1, _uzun_medyan3)

        # Ara piyasa mesajı yalnız TAM taramadaki bütün uygun TRY coinleriyle
        # hesaplanır. Hızlı taramadaki hareketli coin seçimi piyasa ölçümünü bozmaz.
        if tam_tarama:
            _paper_market = _piyasa_ara_rejim_hesapla(btc_d, piyasa_degisim1leri, piyasa_degisim3leri, piyasa_degisim24leri)
            PAPER_REGIME = _paper_market["rejim"] if _paper_market else None
            PAPER_REGIME_TIME = time.time()
            piyasa_ara_durum_degerlendir(
                btc_d,
                piyasa_degisim1leri,
                piyasa_degisim3leri,
                piyasa_degisim24leri,
                ticker_fiyat_haritasi,
            )

        # --------------------------------------------------
        # 60DK BAĞIMSIZ GÖRECELİ GÜÇ BONUSU
        # Öğrenme raporunda en güçlü eşikler:
        #   Coin - BTC 60dk > +0.98
        #   Coin - piyasa 60dk > +0.87
        # Bu bonus AL kapısını / AI skorunu DEĞİŞTİRMEZ. Yalnız bilgi ve eşit
        # Radar skorlarında öncelik amacıyla tutulur; gerçek sonucu AL öğrenmesi ölçer.
        # Hızlı taramada piyasa medyanı yalnız hareket eden coinlerden sapmasın diye
        # son TAM taramanın medyanı kullanılır.
        if tam_tarama and piyasa_degisim1leri:
            SON_PIYASA_MEDYAN_60 = statistics.median(piyasa_degisim1leri)
        piyasa_medyan60 = SON_PIYASA_MEDYAN_60
        btc60 = float(btc_d.get("1s", 0) or 0)

        for _a in adaylar:
            _coin60 = float(_a.get("degisim1", 0) or 0)
            _btc_rel60 = _coin60 - btc60
            _piy_rel60 = _coin60 - piyasa_medyan60
            _bonus = int(_btc_rel60 > 0.98) + int(_piy_rel60 > 0.87)
            _a["coin_btc_60"] = round(_btc_rel60, 2)
            _a["coin_piyasa_60"] = round(_piy_rel60, 2)
            _a["goreceli_guc_bonus"] = _bonus

        adaylar.sort(
            # Radar ana sıralama olarak kalır; bonus yalnız eşit Radar skorunda öncelik verir.
            key=lambda x: (x["radar_skoru"], x.get("goreceli_guc_bonus", 0), x["genel_skor"]),
            reverse=True
        )

        radar_top10 = adaylar[:10]

        # Radar Top10 dışında, hareket teyidi yüksek coinleri de teknik motora sok.
        guc_top10 = sorted(
            [a for a in adaylar if a.get("guc_havuzu_adayi")],
            key=lambda x: (
                x.get("dinamik_teyit_sayisi", 0),
                1 if x.get("basamakli_trend") else 0,
                x.get("genel_skor", 0),
                x.get("radar_skoru", 0),
            ),
            reverse=True
        )[:10]

        # Radar dışında Mikro Ön Alarm'a düşen en güçlü coinleri de ayrıca koru.
        # Böylece düşük Radar skoru nedeniyle Top10 dışında kalıp erken hareket kaçmaz.
        mikro_on_top = sorted(
            [a for a in adaylar if a.get("mikro_on_alarm")],
            key=lambda x: (
                1 if x.get("ticker_v_adayi") else 0,
                x.get("hizli_degisim3", 0),
                x.get("hizli_degisim5", 0),
                x.get("hacim", 0),
                x.get("radar_skoru", 0),
            ),
            reverse=True
        )[:8]

        # V11'in RLC tipi göreceli liderlerini Radar/Mikro sıralamasından
        # bağımsız koru. Asıl AL kararı aşağıdaki H motoru ve özel kapıda verilir.
        goreceli_top = sorted(
            [a for a in adaylar if a.get("goreceli_on_alarm")],
            key=lambda x: (
                min(float(x.get("goreceli_btc60_on", 0) or 0),
                    float(x.get("goreceli_piyasa60_on", 0) or 0)),
                x.get("radar_skoru", 0),
                x.get("hacim", 0),
            ),
            reverse=True,
        )[:8]

        # Aynı coin listelerde varsa tek kez analiz edilir.
        top10 = []
        gorulenler = set()
        for aday in radar_top10 + guc_top10 + mikro_on_top + goreceli_top:
            symbol = aday.get("symbol")
            if symbol in gorulenler:
                continue
            gorulenler.add(symbol)
            top10.append(aday)

        print(
            f"Teknik havuz: RadarTop10={len(radar_top10)} | "
            f"ÇokluGüç={len(guc_top10)} | MikroÖn={len(mikro_on_top)} | "
            f"GöreceliLider={len(goreceli_top)} | Benzersiz={len(top10)}"
        )

        # API optimizasyonu: pahalı 1 dk mum çağrısı yalnız gerçekten teknik motora kalan coinlerde yapılır.
        for a in top10:
            mikro = mikro_ivme_hesapla(a["symbol"])
            a["mikro"] = mikro
            mikro_skor = float(mikro.get("skor", 0) or 0)
            a["mikro_aday"] = bool(
                mikro
                and not mikro.get("sisti", False)
                and mikro_skor >= 55
                and float(mikro.get("d3", 0) or 0) >= 0.25
                and float(mikro.get("d5", 0) or 0) >= 0.35
                and (mikro.get("fiyat_ivme") or mikro.get("basamak"))
                and (mikro.get("hacim_ivmeleniyor") or float(mikro.get("hacim1x", 0) or 0) >= 1.30)
                and float(a.get("btc_fark3", 0) or 0) >= -0.8
            )
            a["v_donus_adayi"] = bool(
                mikro.get("v_adayi")
                and float(mikro.get("v_dusus", 0) or 0) >= V_MIN_DUSUS
                and float(mikro.get("v_toparlanma", 0) or 0) >= V_MIN_TOPARLANMA
                and float(mikro.get("v_geri_alim", 0) or 0) >= V_MIN_GERI_ALIM
                and int(mikro.get("v_dip_yasi", 99) or 99) <= V_MAX_DIP_YASI_DK
                and (
                    float(mikro.get("v_hacim_orani", 0) or 0) >= V_MIN_HACIM_ORANI
                    or float(mikro.get("hacim1x", 0) or 0) >= 1.20
                )
                and float(a.get("btc_fark3", 0) or 0) >= -1.0
                and not mikro.get("sisti", False)
            )

            # Normal Radar kapısından gelmeyen coin ancak gerçek mikro teyit aldıysa
            # teknik AL motoruna geçebilir. Mikro teyit yoksa burada elenir.
            if a.get("mikro_on_alarm") and not a.get("assistant_ana_aday"):
                if a["v_donus_adayi"]:
                    a["radar_kategori"] = "✅ V Dönüş"
                    a["assistant_ana_aday"] = True
                elif a["mikro_aday"]:
                    a["erken_aday"] = True
                    a["radar_kategori"] = "🌱 Mikro Erken"
                    a["assistant_ana_aday"] = True
                else:
                    a["mikro_on_alarm_reddedildi"] = True

        # Mikro ön alarmdan gelip teyit alamayanları teknik API çağrısından önce çıkar.
        top10 = [
            a for a in top10
            if a.get("assistant_ana_aday") and not a.get("mikro_on_alarm_reddedildi")
        ]

        # O anki piyasa rejimini tüm taranan coinlerin 3 saatlik medyanından çıkar.
        # V52 kalite katmanı güçlü rejimde Kalıcılık önerisini yalnız burada kullanır.
        piyasa_medyan3_anlik = statistics.median(piyasa_degisim3leri) if piyasa_degisim3leri else 0.0

        # H mantığı: Radar Top10 + Çoklu Güç + teyitli Mikro Erken üzerinde teknik analiz + karar motoru.
        for a in top10:
            teknik = teknik_analiz_hesapla(a["symbol"])
            a["teknik"] = teknik
            karar = h_karar_hesapla(a)
            a.update(karar)
            # Sonraki kalite katmanları yalnız H motorunun ürettiği gerçek AL'ı
            # süzer. Güçlü Erken yolu hiçbir BEKLE/SAT adayını sonradan AL yapmaz.
            a["h_ilk_karar"] = a.get("karar", "🟡 BEKLE")
            giris_k, devam_g = destek_skorlari(a)
            a["giris_kalitesi"] = giris_k
            a["devam_gucu"] = devam_g
            a["erken_puan"] = round(float((a.get("mikro") or {}).get("skor", 0) or 0), 1)
            kal_skor, kal_etiket, kal_nedenler = kalicilik_skoru_hesapla(a)
            a["kalicilik_skoru"] = kal_skor
            a["kalicilik_etiket"] = kal_etiket
            a["kalicilik_nedenler"] = kal_nedenler

            # V52: haftalık kod önerilerini S49 ölçeğinde birleşik kalite katmanına uygula.
            # Yeni AL üretmez; mevcut AL'ı daha seçici hale getirir.
            kod_onerisi_kalite_katmani(a, piyasa_medyan3_anlik)
            # V22: S49'ın sonraki mesaj kapıları uygulanmadan önce V11, V12 ve
            # Main13'ün bu adaya AL deyip demeyeceğini gölge etiket olarak sakla.
            # Etiketler Telegram üretmez; yalnız +%5 sonuç karşılaştırmasına girer.
            capraz_bot_golge_etiketle(a)
            # H=BEKLE + BTC ayrışma/momentum profili de yalnız gölgede ölçülür.
            # Bu fonksiyon karar veya Telegram mesajı üretmez.
            btc_momentum_bekle_golge_etiketle(a)
            # Kod önerisi kalitesi mesaj puanı değildir; AL seçimi/sıralaması ve keşif raporunda kullanılır.
            # AL mesajı için 10 nedenden en az 3 ana neden (trend, momentum, hacim, BTC farkı, liderlik) şart.
            ana_neden_uygun = neden_kontrolu(a)
            if a.get("karar") == "🟢 AL" and not ana_neden_uygun:
                a["karar"] = "🟡 BEKLE"
                a.setdefault("nedenler", []).append(
                    f"Ana neden eşiği karşılanmadı ({a.get('neden_ana_sayi', 0)}/5; en az 3 gerekli)"
                )
                al_karar_izi(a.get("symbol", "?"), "neden", "VETO", ana_neden=a.get("neden_ana_sayi", 0))

            ath_uygun, ath_eksikler = ath_benzeri_kapisi(a)
            erken_uygun, erken_eksikler = guclu_erken_uyari_kapisi(a)
            goreceli_uygun, goreceli_eksikler = goreceli_lider_kapisi(a)
            mikro_erken_uygun, mikro_erken_eksikler = mikro_erken_uyari_kapisi(a)
            v_donus_uygun, v_donus_eksikler = v_donus_uyari_kapisi(a)
            secili_uygun, secili_eksikler = secili_al_kapisi(a)
            firsat_uygun, firsat_eksikler = s49_firsat_kapisi(a)
            dusen_uygun, dusen_eksikler = dusen_piyasa_firsati_kapisi(a)
            h_ilk_al = a.get("h_ilk_karar") == "🟢 AL"
            mesaj_adayi = bool(a.get("orijinal_s49_aday", True))
            v_ana_neden_uygun = int(a.get("neden_ana_sayi", 0) or 0) >= V_MIN_ANA_NEDEN

            # Canlı Telegram önceliği yalnız Üst Düzey Fırsattadır. Eski özel
            # yollar karşılaştırma için etiketlenir, fakat gölgede tutulur.
            # 1) ATH benzeri yalnız gölgede öğrenilir; tek başına Telegram üretmez
            # 2) GMT tipi, yüksek hacimli Güçlü Erken yol
            # 3) BAT tipi, kısa ivmesi teyitli Mikro Erken yol
            # 4) Mum saymadan tepe-dip-toparlanma teyitli V Dönüş yolu
            # 5) Özel kalıba tam uymasa da genel kaliteyi geçen Seçili AL
            # 6) H-AL + Genel Güç + Rel60/Devam + 2/5 ile S49 Fırsat
            # Göreceli Lider V22'de yalnız gölgede ölçülür ve mesaj üretmez.
            # Tümü H motorunun başlangıçta AL demesini ve kendi teyitlerini ister.
            if (
                mesaj_adayi and h_ilk_al and firsat_uygun
                and a.get("s49_ust_duzey_firsat")
            ):
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "s49_ust_duzey"
                a.setdefault("nedenler", []).append(
                    "S49 Üst Düzey Fırsat: Kod Genel + ADX + Genel/Devam + Kod Kalitesi birlikte güçlü"
                )
                al_karar_izi(
                    a.get("symbol", "?"), "s49_ust_duzey", "GEÇTİ",
                    genel=float(a.get("kod_oneri_genel_norm", 0) or 0),
                    adx=float((a.get("teknik") or {}).get("adx", 0) or 0),
                    ai=float(a.get("ai_skoru", 0) or 0),
                    devam=float(a.get("devam_gucu", 0) or 0),
                    kalite=float(a.get("kod_oneri_kalite", 0) or 0),
                )
            elif mesaj_adayi and h_ilk_al and ana_neden_uygun and erken_uygun:
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "guclu_erken"
                a.setdefault("nedenler", []).append(
                    "Güçlü Erken Uyarı: yüksek hacim + devam + kalıcılık + Rel +2"
                )
                al_karar_izi(a.get("symbol", "?"), "guclu_erken", "GEÇTİ")
            elif mesaj_adayi and h_ilk_al and ana_neden_uygun and mikro_erken_uygun:
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "mikro_erken"
                a.setdefault("nedenler", []).append(
                    "Mikro Erken Uyarı: güçlü 1-3-5dk ivmesi + temiz teknik başlangıç"
                )
                al_karar_izi(a.get("symbol", "?"), "mikro_erken", "GEÇTİ")
            elif mesaj_adayi and h_ilk_al and v_ana_neden_uygun and v_donus_uygun:
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "v_donus"
                a.setdefault("nedenler", []).append(
                    "V Dönüş Teyitli: dipten hızlı toparlanma + geri alım + teknik onay"
                )
                al_karar_izi(a.get("symbol", "?"), "v_donus", "GEÇTİ")
            elif mesaj_adayi and h_ilk_al and ana_neden_uygun and secili_uygun:
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "secili_al"
                a.setdefault("nedenler", []).append(
                    "Seçili AL: genel kalite + teknik teyit + sağlıklı momentum"
                )
                al_karar_izi(a.get("symbol", "?"), "secili_al", "GEÇTİ")
            elif mesaj_adayi and h_ilk_al and firsat_uygun:
                # V32 ikinci canlı yol: özel kapılardan geçemeyen fakat H'nin AL
                # dediği ve raporlarda ayırıcı çıkan güç bileşenlerini taşıyan aday.
                a["karar"] = "🟢 AL"
                a["mesaj_kapisi"] = "s49_firsat"
                a.setdefault("nedenler", []).append(
                    "S49 Fırsat gölge: H-AL + Kod Genel Güç + 60dk göreceli güç/Devam + 2/5 neden"
                )
                al_karar_izi(
                    a.get("symbol", "?"), a.get("mesaj_kapisi"), "GEÇTİ",
                    genel=float(a.get("kod_oneri_genel_norm", 0) or 0),
                    devam=float(a.get("devam_gucu", 0) or 0),
                    kalite=float(a.get("kod_oneri_kalite", 0) or 0),
                    ust_destek=int(a.get("s49_ust_duzey_destek", 0) or 0),
                    rel60=bool(a.get("kod_oneri_rel60_uygun")),
                    ana_neden=int(a.get("neden_ana_sayi", 0) or 0),
                )
            elif dusen_uygun:
                # Canlı başarı bozulduğu için bu yol yeniden yalnız gölgede.
                # Telegram üretmez; ayrı öğrenme kaydıyla 3 saat ölçülür.
                a["karar"] = "🟡 BEKLE"
                a["mesaj_kapisi"] = "dusen_piyasa_firsati_golge"
                a["dusen_piyasa_golge"] = True
                a.setdefault("nedenler", []).append(
                    "Düşen Piyasa Fırsatı gölge: güçlü 60dk ayrışma + 3/5dk kısa tepki"
                )
                al_karar_izi(
                    a.get("symbol", "?"), "dusen_piyasa_firsati", "GÖLGE",
                    rejim=a.get("dusen_piyasa_rejimi", ""),
                    coin_btc60=float(a.get("coin_btc_60", 0) or 0),
                    coin_piyasa60=float(a.get("coin_piyasa_60", 0) or 0),
                )
            elif h_ilk_al:
                a["karar"] = "🟡 BEKLE"
                a["mesaj_kapisi"] = "bekle"
                tum_eksikler = list(dict.fromkeys(
                    ath_eksikler + erken_eksikler + goreceli_eksikler + mikro_erken_eksikler
                    + v_donus_eksikler + secili_eksikler + firsat_eksikler
                ))
                if not mesaj_adayi:
                    tum_eksikler.insert(0, "yalnız gölge adayı; Telegram kapalı")
                if ath_uygun:
                    tum_eksikler.insert(0, "ATH Benzeri yalnız gölgede; başka canlı kapı geçilmedi")
                    al_karar_izi(
                        a.get("symbol", "?"), "ath_golge", "İZLENİYOR",
                        neden="ATH Benzeri tek başına Telegram AL üretmez"
                    )
                a.setdefault("nedenler", []).append(
                    "Özel/Seçili AL mesaj kapısı: " + "; ".join(tum_eksikler)
                )
                al_karar_izi(
                    a.get("symbol", "?"), "mesaj_kapisi", "VETO",
                    neden="; ".join(tum_eksikler)
                )
            else:
                a["mesaj_kapisi"] = "bekle"

            # Üst Düzey dışındaki eski canlı yollar artık Telegram üretmez.
            # Aynı giriş fiyatından üç saat gölgede tutuldukları için Seçili AL,
            # normal S49 Fırsat ve diğer başlıklarla karşılaştırma devam eder.
            alt_yollar = {
                "guclu_erken", "mikro_erken", "v_donus",
                "secili_al", "s49_firsat",
            }
            if a.get("mesaj_kapisi") in alt_yollar:
                kesif_gozlem_baslat(a, btc_d, piyasa_medyan3_anlik)
                _, gec_getiri, _ = gec_kalma_canli_kontrolu(a)
                a["s49_guclu_devam"] = bool(
                    gec_getiri > S49_UST_GUCLU_DEVAM_ESIK
                )
                al_ogrenme_baslat(
                    a,
                    btc_d,
                    piyasa_fiyatlari,
                    piyasa_medyan3_anlik,
                    ticker_fiyat_haritasi.get("BTCTRY", 0),
                    kayit_tipi=S49_ALT_YOL_GOLGE_KAYIT_TIPI,
                )
                a["karar"] = "🟡 BEKLE"
                a.setdefault("nedenler", []).append(
                    "Yalnız Üst Düzey Fırsat Telegram'a açık; bu yol gölgede ölçülüyor"
                )

            # Düşen piyasa yolu Telegram ve +%5 bildirimi üretmeden üç saat
            # izlenir; +%2/+%3/+%5 ve yanlış tepki ayrı raporlanır.
            if a.get("dusen_piyasa_golge"):
                al_ogrenme_baslat(
                    a,
                    btc_d,
                    piyasa_fiyatlari,
                    piyasa_medyan3_anlik,
                    ticker_fiyat_haritasi.get("BTCTRY", 0),
                    kayit_tipi="dusen_piyasa_golge",
                )

            # Coin daha önce AL aldıysa, canlı teknik durumunu dinamik çıkış motoruna taşı.


            # --------------------------------------------------
            # AL DEBUG LOG
            # Telegram'a hiçbir şey göndermez.
            # Railway logunda coin neden AL / BEKLE olduğunu gösterir.
            # --------------------------------------------------
            if teknik:
                ema20 = teknik.get("ema20")
                ema50 = teknik.get("ema50")
                rsi = teknik.get("rsi")
                macd_hist = teknik.get("macd_hist")
                adx = teknik.get("adx")
                fiyat = a.get("fiyat", 0)
                kategori = a.get("radar_kategori", "")
                ai_skor = a.get("ai_skoru", 0)

                ema_ok = (
                    ema20 is not None
                    and ema50 is not None
                    and fiyat
                    and ema20 > ema50
                    and fiyat > ema20
                )
                macd_ok = macd_hist is not None and macd_hist > 0

                if a.get("erken_aday"):
                    rsi_ok = rsi is not None and 48 <= rsi <= 70
                    adx_ok = adx is not None and adx >= 30
                    skor_ok = ai_skor >= 80
                elif "Elit" in kategori:
                    rsi_ok = rsi is not None and 45 <= rsi <= 75
                    adx_ok = adx is not None and adx >= 28
                    skor_ok = ai_skor >= 85
                elif "Yıldız" in kategori:
                    # Yıldızlarda normal teknik kapıyı göster.
                    # H tipi istisnai devam varsa karar motoru ayrıca AL verebilir.
                    rsi_ok = rsi is not None and 48 <= rsi <= 70
                    adx_ok = adx is not None and adx >= 30
                    skor_ok = ai_skor >= 85
                else:
                    rsi_ok = rsi is not None and 48 <= rsi <= 75
                    adx_ok = adx is not None and adx >= 27
                    skor_ok = ai_skor >= 80

                def durum(ok):
                    return "✅" if ok else "❌"

                rsi_txt = "NA" if rsi is None else f"{rsi:.1f}"
                adx_txt = "NA" if adx is None else f"{adx:.1f}"
                macd_txt = "NA" if macd_hist is None else f"{macd_hist:.5f}"

                print(
                    f"[AL DEBUG] {a['symbol']} | {a.get('karar', '🟡 BEKLE')} | "
                    f"{kategori} | "
                    f"EMA {durum(ema_ok)} | "
                    f"RSI {rsi_txt} {durum(rsi_ok)} | "
                    f"MACD {macd_txt} {durum(macd_ok)} | "
                    f"ADX {adx_txt} {durum(adx_ok)} | "
                    f"AI {ai_skor}/100 {durum(skor_ok)} | "
                    f"Radar {a.get('radar_skoru', 0)} | "
                    f"KodKalite {a.get('kod_oneri_kalite', 0)}/100"
                )
            else:
                print(
                    f"[AL DEBUG] {a['symbol']} | 🟡 BEKLE | "
                    f"Teknik veri alınamadı"
                )

        # V27: Önceki gerçek AL'ların 5/10 dakika sonraki durumunu, bu taramanın
        # tam teknik havuzuyla eşleştir. Canlı AL kararı ve Telegram değişmez.
        paper_safe(paper_strength, top10)
        iki_asamali_teyit_guncelle(top10, ticker_fiyat_haritasi)

        # V57: Her teknik adayı karar anında kayda al. Bu sayede +%5 yapan ama alınmayan
        # coinlerde sorunun adaylık, AI kararı, risk, teyit, tekrar veya bütçe olup olmadığı görülür.
        for _iz in top10:
            _bp, _be, _bn = bes_plus_profil_yumusak(_iz)
            _mik = _iz.get("mikro") or {}
            al_karar_izi(
                _iz.get("symbol", "?"),
                "aday",
                _iz.get("karar", "BEKLE"),
                kategori=_iz.get("radar_kategori", ""),
                ai=float(_iz.get("ai_skoru", 0) or 0),
                radar=float(_iz.get("radar_skoru", 0) or 0),
                profil=float(_bp or 0),
                devam=float(_iz.get("devam_gucu", 0) or 0),
                kalicilik=float(_iz.get("kalicilik_skoru", 0) or 0),
                hacim=float(_iz.get("hacim", 0) or 0),
                risk=str(_iz.get("risk", "")),
                d1=float(_mik.get("d1", 0) or 0),
                d3=float(_mik.get("d3", 0) or 0),
                d5=float(_mik.get("d5", 0) or 0),
                d10=float(_mik.get("d10", 0) or 0),
            )

        # V51 3 günlük keşif: AL olup olmadığına bakmadan teknik havuzdaki güçlü adayları
        # gölge olarak 3 saat izler. Böylece bot sadece kendi AL'larından değil,
        # sonradan en çok güçlenen kaçırılmış coinlerden de kod önerisi çıkarabilir.
        for _kesif_aday in top10:
            kesif_gozlem_baslat(_kesif_aday, btc_d, piyasa_medyan3_anlik)

        # AL kalite koruması: Assistant AL bekletilmez.
        # Yalnızca çok düşük hacim + kısa vade aynı anda sönüyorsa bariz zayıflık veto edilir.
        for _a in top10:
            if _a.get("karar") == "🟢 AL":
                _m = _a.get("mikro") or {}
                if _m:
                    _gh = float(_a.get("hacim", 0) or 0)
                    _d1 = float(_m.get("d1", 0) or 0)
                    _d3 = float(_m.get("d3", 0) or 0)
                    _h1 = float(_m.get("hacim1x", 0) or 0)
                    _hi = float(_m.get("hacim_ivme", 0) or 0)

                    cok_zayif_hacim = _gh < 0.30 and _h1 < 0.80 and _hi < 1.00
                    mikro_sonuyor = _d1 < -0.15 and _d3 <= 0.10

                    if cok_zayif_hacim and mikro_sonuyor:
                        print(
                            f"[AL MIKRO VETO] {_a.get('symbol')} | "
                            f"Hacim={_gh:.2f}x | 1dkHacim={_h1:.2f}x | İvme={_hi:.2f}x | "
                            f"1dk={_d1:+.2f}% | 3dk={_d3:+.2f}%"
                        )
                        al_karar_izi(_a.get("symbol", "?"), "mikro", "VETO", neden="çok zayıf hacim + mikro sönüş", hacim=_gh, d1=_d1, d3=_d3)
                        _a["karar"] = "🟡 BEKLE"

        # V31: S49 mesaj dışı V12 adayını 5 dakika sonra yalnız gölgede ölç.
        # Teyitte geçen ve reddedilen adaylar 3 saat izlenir; Telegram üretilmez.
        v12_kurtarma_guncelle(
            top10,
            ticker_fiyat_haritasi,
            btc_d,
            piyasa_fiyatlari,
            piyasa_medyan3_anlik,
            ticker_fiyat_haritasi.get("BTCTRY", 0),
        )

        # İlk aday sıralamasını Radar yapar; H motorundan sonra en güçlü teknik fırsat üste çıkar.
        top10.sort(
            key=lambda x: (
                x.get("kod_oneri_kalite", 0),
                x.get("kod_oneri_momentum_blok", 0),
                x.get("ai_skoru", 0),
                x.get("radar_skoru", 0),
            ),
            reverse=True
        )

        if not top10:
            print("Şu an uygun aday yok.")
        else:
            gonderilecekler = []

            for a in top10:
                symbol = a["symbol"]
                karar = a.get("karar", "🟡 BEKLE")
                onceki_karar = son_ai_kararlar.get(symbol)

                # Telegram yalnızca gerçek AL kararlarında konuşur.
                # BEKLE ve SAT/PAS arka planda/loglarda izlenmeye devam eder.
                if "🟢 AL" not in karar:
                    son_ai_kararlar[symbol] = karar
                    al_karar_izi(symbol, "telegram", "GELMEDİ", neden=f"karar={karar}")
                    continue

                # Savunma katmanı: sınıflandırma değişse bile canlı Telegram'a
                # yalnız S49 Üst Düzey Fırsat çıkabilir.
                if a.get("mesaj_kapisi") != "s49_ust_duzey":
                    son_ai_kararlar[symbol] = karar
                    al_karar_izi(
                        symbol, "telegram", "GELMEDİ",
                        neden="yalnız S49 Üst Düzey Fırsat canlı"
                    )
                    continue

                # V31 geç-kalma ölçümü: %2 bandını rapor için kaydet.
                # Sonuç canlı Telegram AL mesajını artık engellemez.
                gec_kalma_kabul, gec_kalma_getiri, gec_kalma_neden = gec_kalma_canli_kontrolu(a)
                a["s49_guclu_devam"] = bool(
                    gec_kalma_getiri > S49_UST_GUCLU_DEVAM_ESIK
                )
                if not gec_kalma_kabul:
                    al_karar_izi(
                        symbol, "gec_kalma", "VETO",
                        neden=gec_kalma_neden,
                        getiri=gec_kalma_getiri,
                    )
                    continue

                # Only mark AL after the flow gate; a waiting candidate can retry.

                # Aynı AL kararını tekrar gönderme.
                if onceki_karar == karar:
                    al_karar_izi(symbol, "telegram", "GELMEDİ", neden="aynı AL kararı tekrar")
                    continue

                # Karar AL -> BEKLE -> AL şeklinde değişse veya bot yeniden başlasa bile,
                # ilk AL'ın üç saatlik sonuç takibi sürerken aynı coini tekrar mesajlama.
                if aktif_al_takibi_var_mi(symbol):
                    al_karar_izi(
                        symbol, "telegram", "GELMEDİ",
                        neden="aktif AL takibi sürüyor; tekrar mesaj engellendi"
                    )
                    continue

                if not S49_RAPOR_MODU:
                    a['s49_akis'] = s49_akis_olc(a)
                    if s49_akis_bekle(a['s49_akis']):
                        son_ai_kararlar[symbol] = "🟡 BEKLE"
                        al_karar_izi(symbol, "telegram", "GELMEDİ", neden="S49 akış: satış baskısı; yeniden değerlendir")
                        print(f"[S49 AKIS BEKLE] {symbol}", flush=True)
                        continue
                son_ai_kararlar[symbol] = karar

                al_karar_izi(
                    symbol,
                    "rapor_modu" if S49_RAPOR_MODU else "telegram",
                    "GÖLGEDE ÖLÇÜLECEK" if S49_RAPOR_MODU else "GÖNDERİLECEK",
                )
                gonderilecekler.append(a)

            if not gonderilecekler:
                print("Yeni AL kararı yok. Telegram sessiz.")
            else:
                mesaj = ""

                for a in gonderilecekler:
                    teknik = a.get("teknik")
                    if not teknik:
                        continue

                    mikro = a.get("mikro") or {}
                    neden_saglanan = a.get("neden_saglanan", [])
                    # Sayı tüm 10 ölçütü kapsar; metinde yalnızca en çok üç ana uygun neden gösterilir.
                    oncelik = [
                        "Momentum hızlanıyor", "Hacim hızlanıyor",
                        "BTC farkı açılıyor", "Lider güçleniyor", "Basamaklı trend korunuyor",
                    ]
                    gorunen_nedenler = [n for n in oncelik if n in neden_saglanan][:3]
                    momentum_etiketi = (
                        "💪 ÇİFT MOMENTUM ✅"
                        if a.get("kod_oneri_d3_ok") and a.get("kod_oneri_d5_ok")
                        else "⚡ TEK MOMENTUM"
                    )
                    neden_satir = (
                        f"📌 Neden: {a.get('neden_sayi', 0)}/10 | "
                        f"Önemli neden: {a.get('neden_ana_sayi', 0)}/5 | {momentum_etiketi}"
                    )
                    if a.get("mesaj_kapisi") == "dusen_piyasa_firsati":
                        neden_satir = (
                            f"📌 Kısa tepki teyidi | 60dk BTC farkı "
                            f"%{float(a.get('coin_btc_60', 0) or 0):+.2f} | "
                            f"Piyasa farkı %{float(a.get('coin_piyasa_60', 0) or 0):+.2f}"
                        )
                    gorunen_coin = a['symbol'][:-3] if a['symbol'].endswith("TRY") else a['symbol']
                    sinyal_sira, onceki_5 = _sinyal_sira_hazirla(a.get("symbol", ""))
                    sira_prefix = _sira_etiketi(sinyal_sira)
                    onceki_5_etiket = " | Önceki +%5 ✅" if onceki_5 else ""
                    guclu_erken_baslik = (
                        "🚨 GÜÇLÜ ERKEN UYARI\n"
                        if a.get("mesaj_kapisi") == "guclu_erken"
                        else ""
                    )
                    mikro_erken_baslik = (
                        "🌱 MİKRO ERKEN UYARI\n"
                        if a.get("mesaj_kapisi") == "mikro_erken"
                        else ""
                    )
                    v_donus_baslik = (
                        "✅ V DÖNÜŞ TEYİTLİ\n"
                        if a.get("mesaj_kapisi") == "v_donus"
                        else ""
                    )
                    secili_al_baslik = (
                        "🟢 SEÇİLİ AL\n"
                        if a.get("mesaj_kapisi") == "secili_al"
                        else ""
                    )
                    s49_firsat_baslik = (
                        "⚡ S49 FIRSAT\n"
                        if a.get("mesaj_kapisi") == "s49_firsat"
                        else ""
                    )
                    s49_ust_duzey_baslik = (
                        ("💎💎 S49 ÜST DÜZEY FIRSAT\n" if s49_ust_profil(a) else "💎 S49 ELİT FIRSAT\n")
                        if a.get("mesaj_kapisi") == "s49_ust_duzey"
                        else ""
                    )
                    a['s49_buyuk_eski'] = s49_buyuk_hareket_adayi(a)
                    akis_ok = s49_akis_teyit(a.get('s49_akis', {}))
                    a['s49_buyuk_yeni'] = bool(a['s49_buyuk_eski'] and akis_ok)
                    a['s49_seviye'] = s49_seviye_belirle(a, akis_ok)
                    s49_ust_duzey_baslik = s49_seviye_baslik(a['s49_seviye']) + "\n"
                    guclu_erken_baslik = mikro_erken_baslik = v_donus_baslik = secili_al_baslik = s49_firsat_baslik = ""
                    guclu_devam_baslik = (
                        ""
                        if a.get("s49_guclu_devam")
                        else ""
                    )
                    dusen_piyasa_baslik = (
                        "🔻 DÜŞEN PİYASA FIRSATI\n"
                        if a.get("mesaj_kapisi") == "dusen_piyasa_firsati"
                        else ""
                    )
                    v_donus_satir = ""
                    if a.get("mesaj_kapisi") == "v_donus":
                        v_donus_satir = (
                            f"V: düşüş %-{float(mikro.get('v_dusus', 0) or 0):.2f} | "
                            f"toparlanma %+{float(mikro.get('v_toparlanma', 0) or 0):.2f} | "
                            f"geri alım %{float(mikro.get('v_geri_alim', 0) or 0):.0f}\n"
                        )
                    d3 = float(mikro.get("d3", 0) or 0)
                    d5 = float(mikro.get("d5", 0) or 0)
                    adx_degeri = float(teknik.get("adx", 0) or 0)
                    trend_gucu_etiketi = (
                        "Çok Güçlü" if adx_degeri >= HAFTALIK_GOLGE_ADX_ESIK
                        else "Güçlü" if adx_degeri >= 25.0
                        else "Orta" if adx_degeri >= 20.0
                        else "Zayıf"
                    )
                    guc_ozet_satir = (
                        f"Trend Gücü: {trend_gucu_etiketi} (ADX {adx_degeri:.1f})\n"
                        f"Genel Güç: {float(a.get('ai_skoru', 0) or 0):.0f}/100 | "
                        f"Devam Gücü: {float(a.get('devam_gucu', 0) or 0):.0f}/100\n"
                    )
                    firsat_teyit_satir = (
                        f"Fırsat Teyidi: Kod Genel {float(a.get('kod_oneri_genel_norm', 0) or 0):.1f} | "
                        f"Devam {float(a.get('devam_gucu', 0) or 0):.1f} | "
                        f"60dk Güç {'✅' if a.get('kod_oneri_rel60_uygun') else '—'}\n"
                        if a.get("mesaj_kapisi") in {"s49_firsat", "s49_ust_duzey"}
                        else ""
                    )
                    ust_duzey_satir = (
                        f"💎 Kod Kalitesi {float(a.get('kod_oneri_kalite', 0) or 0):.1f} | "
                        f"Teknik destek {int(a.get('s49_ust_duzey_destek', 0) or 0)}/"
                        f"{int(a.get('s49_ust_duzey_toplam_destek', 5) or 5)}\n"
                        + (
                            "⚠️ Kalıcılık 100: doygunluk/geç hareket riski izleniyor.\n"
                            if a.get("s49_ust_duzey_doygunluk") else ""
                        )
                        if a.get("mesaj_kapisi") == "s49_ust_duzey"
                        else ""
                    )
                    rel60_satir = (
                        (
                            f"Piyasa {'çok zayıf' if a.get('dusen_piyasa_rejimi') == 'Çok Zayıf' else 'zayıf'}; "
                            "coin piyasadan güçlü ayrışıyor.\n"
                            "3dk/5dk tepki teyitli ✅\n"
                            "60dk Göreceli Güç: Çok Güçlü\n"
                            "Not: Genel piyasa trendi aşağı; yalnız kısa tepki adayıdır.\n"
                        )
                        if a.get("mesaj_kapisi") == "dusen_piyasa_firsati"
                        else "60dk Göreceli Güç: Güçlü\n"
                        if a.get("kod_oneri_rel60_uygun")
                        else ""
                    )
                    mesaj += (
                        f"{guclu_devam_baslik}{guclu_erken_baslik}{mikro_erken_baslik}{v_donus_baslik}{secili_al_baslik}{s49_ust_duzey_baslik}{s49_firsat_baslik}"
                        f"{sira_prefix} {gorunen_coin} | {a.get('radar_kategori', '')} + 🟢 AL{onceki_5_etiket}\n"
                        f"💰 Fiyat: {round(a['fiyat'], 4)}\n"
                        f"{neden_satir}\n"
                        + guc_ozet_satir
                        + firsat_teyit_satir
                        + ust_duzey_satir
                        + (s49_akis_satir(a["s49_akis"]) if "s49_akis" in a else "")
                        + asama_satir(a)
                        + ("🟢 Anlık giriş akışı teyitli\n" if s49_akis_teyit(a.get("s49_akis") or {}) and not (a.get("hareket_asamasi") or {}).get("risk") else "⏳ Giriş teyidi bekleniyor (5dk takip)\n")
                        + (" • ".join(gorunen_nedenler) + "\n" if gorunen_nedenler else "")
                        + v_donus_satir
                        + rel60_satir
                        + f"Hacim: {a.get('hacim', 0)}x | 3dk: %{d3:+.2f} | 5dk: %{d5:+.2f}\n\n"
                    )
                print(mesaj)
                if S49_RAPOR_MODU:
                    print(
                        f"[S49 RAPOR MODU] {len(gonderilecekler)} canlı AL mesajı "
                        "Telegram'a gönderilmedi; üç saat gölgede ölçülecek."
                    )
                    for _g in gonderilecekler:
                        al_karar_izi(
                            _g.get("symbol", "?"),
                            "rapor_modu",
                            "KAYDEDİLDİ",
                            mesaj_kapisi=_g.get("mesaj_kapisi", ""),
                        )
                else:
                    teslim = telegram_gonder(mesaj)
                    if not teslim:
                        for _g in gonderilecekler:
                            son_ai_kararlar.pop(_g.get("symbol"), None)
                        gonderilecekler = []
                    for _g in gonderilecekler:
                        giris_takibe_al(_g)
                        # Event id önce üretilir; gerçek AL kaydı ile Telegram'dan
                        # önceki gölge gözlem aynı sinyal üzerinde karşılaştırılır.
                        _g["_sinyal_event_id"] = _sinyal_sira_ekle(
                            _g.get("symbol", ""), _g.get("fiyat", 0)
                        )
                        kesif_telegram_isaretle(_g)
                        uzun_kesif_telegram_isaretle(_g)
                        al_karar_izi(_g.get("symbol", "?"), "telegram", "GÖNDERİLDİ")

                # Canlı veya rapor-modu adaylarını yalnız sonuç araştırması için
                # kaydet; pozisyon açılmaz. Rapor kaydı +%5 ara mesajı üretmez.
                piyasa_medyan3 = piyasa_medyan3_anlik
                btc_giris_fiyati = ticker_fiyat_haritasi.get("BTCTRY", 0)
                for _a in gonderilecekler:
                    al_ogrenme_baslat(
                        _a,
                        btc_d,
                        piyasa_fiyatlari,
                        piyasa_medyan3,
                        btc_giris_fiyati,
                        kayit_tipi=(
                            S49_RAPOR_KAYIT_TIPI if S49_RAPOR_MODU else "telegram"
                        ),
                    )

        # Ana radar 60 saniyede bir çalışır. Henüz +%5 mesajı gitmemiş aktif AL varsa
        # aradaki fiyatı 15 saniyede bir kontrol ederek kısa süreli hedef temasını kaçırmaz.
        beklenen = 0
        while beklenen < TARAMA_SURESI:
            sure = min(KAR_TAKIP_SURESI, TARAMA_SURESI - beklenen)
            time.sleep(sure)
            beklenen += sure
            if beklenen >= TARAMA_SURESI:
                continue
            aktif_kar_takibi = any(
                not S49_RAPOR_MODU
                and k.get("kayit_tipi") == "telegram"
                and k.get("hedef_plani") == "s49_3_5_7"
                and 0 <= time.time() - float(k.get("zaman", 0)) <= AL_BILDIR_SURESI
                and not set(AL_BILDIR_HEDEFLER).issubset(k.get("bildirilen_hedefler") or [])
                for k in AL_OGRENME_KAYITLARI
            )
            if not aktif_kar_takibi and not (PAPER and (PAPER["pending"] or any(b["open"] for b in PAPER["books"].values()))):
                continue
            try:
                takip_response = requests.get(
                    "https://api.btcturk.com/api/v2/ticker", timeout=10
                )
                takip_response.raise_for_status()
                al_ogrenme_guncelle(takip_response.json().get("data", []))
            except Exception as e:
                print("+%5 hızlı takip hatası:", e)

    except Exception as e:
        print("Bot genel hata:", e)
        time.sleep(30)
