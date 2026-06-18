#ENGLISH VERSION

Anomaly Analysis Report (Project: Anomaly Guard)

1. Detected Anomalies
Following server log analysis, suspicious activity associated with bot_X was identified.

Comparative Analysis:

Mean Request Duration: bot_X average duration is 4.92 ms, whereas for legitimate users (user_A, user_B, user_C), it fluctuates between 45–55 ms.

Engineering Conclusion: bot_X operates roughly 10 times faster than human users. The standard deviation (std) for the bot is extremely low (0.30), indicating high stability and a lack of latency typical of human interaction.

Correlation Analysis: The correlation between request_duration and request_size for bot_X is -0.30, demonstrating that response time is independent of data volume. This is a primary indicator of automated script execution without actual content processing.

2. Infrastructure Impact
While bot_X requests have not yet triggered widespread 500 Internal Server Error incidents, there is a trend of channel congestion due to the high volume of small, high-speed requests.

Risks: High request frequency from bot_X creates unnecessary overhead on the API Gateway, potentially leading to Rate Limiting triggers for legitimate clients.

3. Recommendations

Blocking/Throttling: Implement a Rate Limiting policy for user_id: bot_X.

Monitoring: Configure automated alerting for any users maintaining a request_duration consistently below 10 ms.

#WERSJA POLSKA

Raport z analizy aktywności anomalnej (Projekt: Anomaly Guard)

1. Wykryte anomalie
Po analizie logów serwera zidentyfikowano podejrzaną aktywność użytkownika bot_X.

Charakterystyka porównawcza:

Średni czas żądania (mean): W przypadku bot_X wynosi on 4.92 ms, podczas gdy średni czas żądania dla zwykłych użytkowników (user_A, user_B, user_C) waha się w granicach 45–55 ms.

Wniosek inżynierski: bot_X działa około 10 razy szybciej niż realni użytkownicy. Odchylenie standardowe (std) dla bota jest niezwykle niskie (0.30), co świadczy o wysokiej stabilności i braku opóźnień charakterystycznych dla zachowań ludzkich.

Analiza korelacji: Korelacja między request_duration a request_size dla bot_X wynosi -0.30, co wskazuje na brak zależności czasu odpowiedzi od ilości danych. Jest to bezpośredni dowód na programowe wykonywanie zapytań bez rzeczywistego przetwarzania treści.

2. Wpływ na infrastrukturę
Chociaż na obecnym etapie zapytania bot_X nie doprowadziły do masowego występowania błędów 500 Internal Server Error, obserwuje się tendencję do obciążania kanałów komunikacyjnych dużą liczbą drobnych, szybkich zapytań.

Ryzyko: Wysoka częstotliwość zapytań od bot_X powoduje niepotrzebne obciążenie API Gateway, co w przyszłości może prowadzić do blokad (Rate Limiting) dla realnych klientów.

3. Rekomendacje

Blokowanie/Ograniczanie: Wdrożenie polityki Rate Limiting dla user_id: bot_X.

Monitoring: Skonfigurowanie automatycznych powiadomień (Alerting) w przypadku pojawienia się użytkowników, których request_duration jest stale poniżej 10 ms.