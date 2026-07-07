# Veri Modeli

Nesneler:
- Candidate: temel profil, deneyim, eğitim, yetenekler
- JobDescription: rol, gereksinimler, tercihler
- Evaluation: tek boyutlu puanlar, açıklamalar
- PerformanceOutcome: zaman içindeki iş performansı, geri dönüş döngüsü

İlişkiler:
- Candidate -> Evaluation (çoklu)
- JobDescription -> Evaluation (çoklu)
- Candidate -> PerformanceOutcome (zaman serisi)
