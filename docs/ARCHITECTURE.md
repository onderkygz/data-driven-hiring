# Mimari

Katmanlar:
- Girdi: CV dosyaları, iş tanımları, performans verisi
- İşleme: OCR, embedding, ranking, denetim
- Çıktı: Sıralı aday listesi, açıklamalar, raporlar
- İzleme: LangSmith, Phoenix, Grafana

Akış:
CV -> OCR -> JSON -> Embedding -> JD ile eşleşme -> Ranking -> Bias audit -> Final liste -> Bildirim -> Performans döngüsü
