# İnsan Kör Değerlendirme ve Cohen's Kappa Özeti

## Test 6 — Mühürlü Held-Out Kör İnsan Değerlendirmesi (56/160 madde dolduruldu)

| Kol | Açık Recall (%95 Wilson GA) | Gizli Recall (%95 Wilson GA) |
|---|---:|---:|
| `baseline_nothink` | — *(puanlanmadı)* | **%61.1** (11/18) `[%38.6–%79.7]` |
| `verified_deep` | **%95.0** (19/20) `[%76.4–%99.1]` | **%83.3** (15/18) `[%60.8–%94.2]` |

### İnsan — LLM Değerlendirici Uyumu (Cohen's Kappa)
- **Genel (N=56):** Ham uyum $p_o = 0.946$, **$\kappa = 0.846$** (neredeyse tam uyum (Landis-Koch)) | Matris: İkisi=1: `42`, İnsan=1/LLM=0: `3`, İnsan=0/LLM=1: `0`, İkisi=0: `11`
- **Açık Gereksinimler (N=20):** $p_o = 1.000$, $\kappa = 1.000$ (neredeyse tam uyum (Landis-Koch))
- **Gizli Gereksinimler (N=36):** $p_o = 0.917$, $\kappa = 0.810$ (önemli düzeyde uyum (Landis-Koch))

- **Eşleştirilmiş Kesin McNemar (Gizli Gereksinimler, N=18):** yalnızca pipeline=1: `5`, yalnızca baseline=1: `1`, iki yönlü $p = 0.2188$

_Story bazlı kör aktör formu hazır (`model_test/results/heldout_human_blind_actors_sheet.csv`, 0/59 dolu; referans transkriptler: `heldout_blind_transcripts.md`)._

_`ae36e95 verified_fast` 80-story aktör formu hazır (`model_test/results/heldout_ae36_fast_actors_80_sheet.csv`, 0/80 dolu; transkriptler: `heldout_blind_transcripts.md`)._

_2. bağımsız puanlayıcı formu hazır (`model_test/results/heldout_human_blind_rater2_36.csv`, 0/36 dolu); doldurulduğunda İnsan-İnsan $\kappa$ otomatik hesaplanır._

## Test 4b — İnsan Kör Zor Müşteri Değerlendirmesi (0/20 satır dolduruldu)

_Henüz puan girilmemiş (`model_test/results/test4_blind_review.csv`)._

## Test 3c — İnsan Kör Soru Değerlendirmesi (0/45 satır dolduruldu)

_Henüz puan girilmemiş (`model_test/results/blind_review.csv`)._
