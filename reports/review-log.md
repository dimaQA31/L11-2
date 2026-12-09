## G-01

```text
id: G-01
test: tests/generated/test_fx_generated.py::test_mid_rate_same_currency_is_one
criterion: —
verdict: accepted
reason: Перевіряє властивість тотожної конвертації: курс валюти до самої себе дорівнює 1.0, assertion порівнює результат із конкретним значенням через pytest.approx. Для властивості критерій «Оракул» не застосовується; policy використано для вибору валідної валюти. Прямої перевірки цієї властивості mid_rate у baseline немає; перевірки тарифів через EUR → EUR не стверджують саме значення mid_rate.
action: прийняти як є.
review_started_at: 17:03
review_finished_at: 17:05
review_minutes: 2
minutes: 2
```


## G-02

```text
id: G-02
test: tests/generated/test_fx_generated.py::test_mid_rate_formula
verdict: rejected
criterion: Оракул
reason: Очікуваний курс обчислюється діленням policy.RATES_TO_EUR[FROM_CUR] на policy.RATES_TO_EUR[TO_CUR], тобто з тієї самої таблиці й за тією самою формулою, що й реалізація mid_rate. Це числова перевірка конкретного курсу зі спільним тарифним оракулом; помилка значення в таблиці змінить і actual, і expected. За зафіксованим критерієм потрібне незалежне очікуване значення, записане в тесті.
action: відхилити; оригінал збережено, переписування не виконано.
review_started_at: 17:05
review_finished_at: 17:06
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-03

```text
id: G-03
test: tests/generated/test_fx_generated.py::test_mid_rate_inverse
verdict: accepted
criterion: —
reason: Перевіряє властивість взаємно обернених курсів: добуток курсів A → B і B → A має дорівнювати 1.0. Для такої властивості «Оракул» не застосовується; assertion перевіряє конкретне співвідношення через pytest.approx. Це нова перевірка порівняно з baseline та прийнятим G-01: вона стосується двох різних валют і обох напрямків. Властивість не підтверджує правильність абсолютних тарифних значень.
action: прийняти як є.
review_started_at: 17:07
review_finished_at: 17:08
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-04

```text
id: G-04
test: tests/generated/test_fx_generated.py::test_mid_rate_unknown_currency
verdict: accepted
criterion: —
reason: Параметризація перевіряє невідомий код XXX окремо у from_currency і to_currency при прямому виклику mid_rate. pytest.raises перевіряє тип ValueError і фрагмент повідомлення Unknown currency. Для винятків «Оракул» не застосовується; у baseline такої перевірки немає. Обидва параметризовані випадки належать одному запису рев’ю.
action: AI-рекомендація: прийняти як є; згенерований файл не змінено.
review_started_at: 17:08
review_finished_at: 17:09
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-05

```text
id: G-05
test: tests/generated/test_fx_generated.py::test_quote_unknown_tier
verdict: rejected
criterion: Новизна
reason: Невідомий тір у quote уже перевіряє ручний test_unknown_tier_raises_value_error, причому з точним текстом повідомлення. Заміна tier99 на no-such-tier залишає той самий клас невалідного входу й ту саму перевірку ValueError; нової перевірки результату немає. До винятків «Оракул» не застосовується, але це не усуває дублювання baseline.
action:  відхилити; оригінал збережено, переписування не виконано.
review_started_at: 17:09
review_finished_at: 17:10
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-06

```text
id: G-06
test: tests/generated/test_fx_generated.py::test_quote_unknown_currency
verdict: accepted
criterion: —
reason: Перевіряє ValueError і фрагмент повідомлення Unknown currency при невідомій вхідній та вихідній валюті саме в публічному виклику quote. У baseline немає перевірки невалідної валюти в quote; прийнятий G-04 викликає mid_rate напряму й не перевіряє проходження цієї валідації через quote. Обидва сценарії містяться в одній тестовій функції; «Оракул» для винятків не застосовується.
action: AI-рекомендація: прийняти як є; згенерований файл не змінено.
review_started_at: 17:10
review_finished_at: 17:11
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-07

```text
id: G-07
test: tests/generated/test_fx_generated.py::test_quote_within_allowance_has_no_spread
verdict: rejected
criterion: Новизна
reason: Головне правило в назві — відсутність спреду в межах ліміту — вже перевіряють ручні test_exact_tier_allowance_is_free для трьох тірів і test_usd_amount_is_converted_to_eur_before_allowance_check для суми нижче ліміту. Заміна суми й валют у цьому безкоштовному класі не додає нового головного правила. Додатковий assertion allowance_total_eur == policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier] стосується нового поля, але за правилом оцінювання головного assertion не є підставою прийняти дубль основної перевірки; до того ж він звіряє поле з тією самою таблицею, що читає реалізація.
action: Оригінал G-07 залишено rejected і збережено без змін; Codex на прохання автора переписав його як R-01 у tests/rewritten/test_fx_rewritten.py (AI-assisted).
review_started_at: 17:12
review_finished_at: 17:13
review_minutes: 1
rewrite_id: R-01
rewrite_author: Codex (AI-assisted)
rewrite_reason: Основною стала нова перевірка значення allowance_total_eur для трьох тірів: очікування 500 / 1000 / 5000 EUR явно записані з вимог, без імпорту policy. У baseline це поле не звіряється; G-08 перевіряє інші поля, G-17 — ключі словника, а не значення лімітів. Нульовий спред для EUR 100 збережено як допоміжну перевірку.
rewrite_started_at: 17:14
rewrite_finished_at: 17:15
rewrite_minutes: 1
minutes: 2
```


## G-08

```text
id: G-08
test: tests/generated/test_fx_generated.py::test_quote_fields_echo_inputs
verdict: accepted
criterion: —
reason: Головне правило — повернення переданих вхідних даних у полях FxQuote. Конкретно звіряються from_currency, to_currency, amount, tier та allowance_used_before_eur=3.5; baseline не перевіряє повернення цих полів і попереднього використання ліміту. Це нова перевірка форми результату з очікуваннями, заданими самим входом, а не тарифами. Додаткові звірки mid_rate через fx.mid_rate і gross_amount через q.mid_rate є перевірками узгодженості й не вважаються незалежним доказом правильності курсу.
action: AI-рекомендація: прийняти як є; згенерований файл не змінено.
review_started_at: 17:16
review_finished_at: 17:17
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-09

```text
id: G-09
test: tests/generated/test_fx_generated.py::test_quote_exactly_at_allowance_boundary_is_within
verdict: accepted
criterion: —
reason: Перевіряє властивість включності межі з ненульовим попереднім використанням: used побудовано так, що used + EUR-еквівалент поточної суми дорівнює ліміту, після чого перевіряються allowance_applied=True і нульовий спред. За поточною таблицею це рівно EUR 500 для tier1, тож тест справді стоїть на межі. На відміну від baseline, де точна межа перевіряється без попереднього використання, тут новий випадок — вичерпання саме залишку ліміту. Policy використано для побудови входу до властивості; тест перевіряє включність налаштованої межі, але не незалежно зафіксоване числове значення тарифного ліміту.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:18
review_finished_at: 17:19
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-10

```text
id: G-10
test: tests/generated/test_fx_generated.py::test_quote_over_allowance_charges_tier_spread
verdict: rejected
criterion: Оракул
reason: Очікуваний spread_pct читається з policy.FX_SPREAD_PCT[tier], а очікувана сума спреду обчислюється з q.gross_amount і цього самого pct. Підміна тарифного відсотка в policy одночасно змінить результат quote та очікування тесту, тому незалежної перевірки правильності тарифу немає. Допоміжний assertion final_amount == gross_amount - spread_amount перевіряє узгодженість полів, але головне заявлене правило — застосування правильного спреду тіру — не отримує незалежного оракула.
action: відхилити; оригінал збережено
review_started_at: 17:19
review_finished_at: 17:20
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-11

```text
id: G-11
test: tests/generated/test_fx_generated.py::test_quote_override_applies_only_when_over_allowance
verdict: accepted
criterion: —
reason: Перевіряє нову поведінку spread_pct_override: передане значення 2.5 застосовується понад ліміт, а в межах ліміту спред залишається нульовим. Очікування 2.5, 0.025 та 0.0 явно задані й походять від переданого override або правила безкоштовної конвертації; policy використано лише для побудови сценаріїв. Baseline і раніше прийняті тести override не перевіряють. За поточною таблицею виконуються обидва сценарії; умовний if означає, що за іншої конфігурації внутрішній сценарій може бути пропущений.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:20
review_finished_at: 17:21
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-12

```text
id: G-12
test: tests/generated/test_fx_generated.py::test_quote_override_zero_is_respected
verdict: accepted
criterion: —
reason: Перевіряє окремий випадок override=0.0 понад ліміт: і spread_pct, і spread_amount мають бути рівно нульовими. Очікування явно задані нульовим override й не виводяться з тарифного спреду. Це новий клас значення параметра порівняно з позитивним override у G-11: нуль має бути застосований, навіть хоча в Python він є falsey. Поточна таблиця дозволяє вибрати тір із ненульовим стандартним спредом, тож тест не пропускається.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:21
review_finished_at: 17:23
review_minutes: 2
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 2
```


## G-13

```text
id: G-13
test: tests/generated/test_fx_generated.py::test_partial_allowance_charges_only_excess_share
verdict: rejected
criterion: Оракул
reason: Для partial_allowance=True тест очікує числову суму спреду q.gross_amount * 0.5 * pct / 100, де pct взято з policy.FX_SPREAD_PCT того самого тіру, який використовує quote. Отже, абсолютне очікування суми залежить від тарифного значення під тестом, а також від поля actual q.gross_amount. Частка 0.5 задана конкретно й сценарій часткового ліміту новий, але це не виправляє спільний оракул для основної числової перевірки.
action: відхилити; оригінал збережено, переписування не виконано.
review_started_at: 17:23
review_finished_at: 17:24
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-14

```text
id: G-14
test: tests/generated/test_fx_generated.py::test_partial_allowance_fully_used_equals_full_spread
verdict: accepted
criterion: —
reason: Перевіряє властивість: за вже вичерпаного ліміту ввімкнення partial_allowance не змінює суму спреду порівняно зі звичайним режимом для того самого входу. Для такої порівняльної властивості «Оракул» не застосовується; pytest.approx перевіряє конкретну рівність результатів двох режимів. Прийняті тести й baseline не перевіряють цю властивість часткового ліміту. Це перевірка узгодженості режимів, а не незалежна перевірка абсолютної тарифної суми.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:24
review_finished_at: 17:25
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-15

```text
id: G-15
test: tests/generated/test_fx_generated.py::test_partial_allowance_flag_ignored_when_within
verdict: accepted
criterion: —
reason: Перевіряє новий сценарій partial_allowance=True для суми, яка ще вкладається в ліміт: allowance_applied має бути True, spread_amount — рівно 0.0. Це конкретна перевірка безкоштовної гілки з увімкненим частковим режимом; baseline цього параметра не використовує, а G-14 стосується вже вичерпаного ліміту. Policy використано для перевірки передумови входу, а нульовий очікуваний спред задано прямо. За поточною таблицею передумова виконується й тест не пропускається.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:26
review_finished_at: 17:27
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-16

```text
id: G-16
test: tests/generated/test_fx_generated.py::test_partial_allowance_zero_amount_no_division_error
verdict: accepted
criterion: —
reason: Для нульової суми, вичерпаного ліміту й partial_allowance=True перевіряє конкретні spread_amount=0.0 та final_amount=0.0. Виклик також має завершитися без винятку ділення на нуль, який спричинив би падіння тесту. Нульовий вхід у цій гілці не перевіряють baseline та попередні прийняті тести. Очікувані нулі не залежать від числового тарифу; назва відповідає перевірюваному крайовому випадку арифметики.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:27
review_finished_at: 17:28
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-17

```text
id: G-17
test: tests/generated/test_fx_generated.py::test_as_dict_rounds_floats_and_keeps_strings
verdict: accepted
criterion: —
reason: Створює FxQuote з явно заданими значеннями й перевіряє конкретні результати округлення amount і mid_rate до шести знаків, збереження рядкового поля та булевого allowance_applied, а також точну множину ключів as_dict. Очікувані значення записані в тесті й не читаються з policy або результату функції. Baseline не викликає as_dict; прийнятий G-08 перевіряє поля об’єкта, а не серіалізацію. Це нові перевірки округлення та форми словника.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:28
review_finished_at: 17:30
review_minutes: 2
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 2
```


## G-18

```text
id: G-18
test: tests/generated/test_fx_generated.py::test_transfer_fee_formula
verdict: rejected
criterion: Оракул
reason: Очікуваний словник transfer_fee побудовано з flat і pct, прочитаних із policy.TRANSFER_FEES[ttype]; реалізація читає ту саму пару тарифів. Total_fee_eur в expected повторює формулу реалізації з цими константами. Тест може виявити помилку арифметичної операції, але не незалежно перевірити правильність самих тарифів, як вимагає зафіксований критерій; параметризація за типами переказів цього не змінює.
action: Оригінал G-18 залишено rejected і збережено без змін; Codex на прохання автора переписав його як R-02 у tests/rewritten/test_fx_rewritten.py (AI-assisted).
review_started_at: 17:30
review_finished_at: 17:32
review_minutes: 2
rewrite_id: R-02
rewrite_author: Codex (AI-assisted)
rewrite_reason: Збережено числову перевірку transfer_fee для EUR 250, але для internal / sepa / swift / card явно задано фіксовану частину, відсоток і кінцеву комісію з вимог. Очікувані підсумки — 0.0 / 0.35 / 15.75 / 3.0 EUR. Перевіряється весь словник; очікування не читаються з policy й не обчислюються з результату функції.
rewrite_started_at: 17:32
rewrite_finished_at: 17:33
rewrite_minutes: 1
minutes: 3
```


## G-19

```text
id: G-19
test: tests/generated/test_fx_generated.py::test_transfer_fee_zero_amount_is_flat_only
verdict: rejected
criterion: Оракул
reason: Числове очікування total_fee_eur для нульової суми дорівнює round(flat, 2), де flat прочитано з тієї самої policy.TRANSFER_FEES, яку використовує transfer_fee. Це звірка абсолютної комісії з поточним тарифом без незалежно записаного очікуваного числа: помилкова фіксована комісія одночасно потрапить у actual і expected. Новий нульовий вхід не усуває порушення критерію оракула.
action: відхилити; оригінал збережено, переписування не виконано.
review_started_at: 17:34
review_finished_at: 17:35
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```


## G-20

```text
id: G-20
test: tests/generated/test_fx_generated.py::test_transfer_fee_unknown_type
verdict: accepted
criterion: —
reason: Передає невідомий тип переказу no-such-type і перевіряє ValueError та фрагмент повідомлення Unknown transfer type. Для винятків «Оракул» не застосовується. Baseline і попередні прийняті тести не перевіряють цей невалідний вхід transfer_fee; перевірки невідомого тіру й валюти стосуються інших аргументів та правил. Це додаткова валідація функції transfer_fee модуля fx, а не перевірка тарифів quote.
action: прийняти як є; згенерований файл не змінено.
review_started_at: 17:35
review_finished_at: 17:36
review_minutes: 1
rewrite_id: 
rewrite_started_at: 
rewrite_finished_at: 
rewrite_minutes: 
minutes: 1
```

