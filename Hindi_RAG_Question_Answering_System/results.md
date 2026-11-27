# Required test queries — document-verified reference answers

The answers below are manually checked against the supplied Hindi PDF to provide a correctness reference. They are **not presented as measured vector-search output**. Run `python test_queries.py` after ingestion to produce the actual retrieved chunks, similarity values, and automatically surfaced citations from ChromaDB.

| # | Required query | Document-supported answer | Source PDF page / section |
|---|---|---|---|
| 1 | SLV-III ने किस उपग्रह को कक्षा में स्थापित किया और किस वर्ष? | SLV-III ने रोहिणी उपग्रह को जुलाई 1980 में कक्षा में स्थापित किया। | Page 8 — 6 · इसरो के वर्ष और SLV-III |
| 2 | कलाम को भारत रत्न किस वर्ष प्राप्त हुआ? | 1997 में। | Page 16 — 14 · पुरस्कार एवं सम्मान |
| 3 | पोखरण-II में कलाम की क्या भूमिका थी? | वे उस समय रक्षा मंत्री के वैज्ञानिक सलाहकार तथा DRDO के प्रमुख थे। उन्होंने परमाणु ऊर्जा विभाग के वैज्ञानिकों के साथ मिलकर केंद्रीय संगठनात्मक भूमिका निभाई। | Page 10 — 8 · पोखरण-II: 1998 के परमाणु परीक्षण |
| 4 | Which institution did Kalam attend to study aeronautical engineering? | Madras Institute of Technology (MIT), Chennai. | Page 7 — 4 · कॉलेज के वर्ष और उड़ान का आकर्षण |
| 5 | Who co-wrote the autobiography, and in what year was it published? | It was co-written with scientist Arun Tiwari and published in 1999. | Page 3 — 1 · ए.पी.जे. अब्दुल कलाम कौन थे? |
| 6 | How and where did Kalam die in 2015? | He collapsed while delivering a lecture to students at the Indian Institute of Management, Shillong, and died shortly afterward on 27 July 2015. | Page 15 — 13 · अंतिम क्षण तक शिक्षक (2007–2015) |

## How to obtain actual RAG output

1. Run `python ingest.py` to extract, chunk, embed, and store the PDF.
2. Run `python test_queries.py`.
3. The program prints the answer, retrieved page, section, chunk ID, and similarity score for each question. Those values come from the vector database and are not hard-coded here.
