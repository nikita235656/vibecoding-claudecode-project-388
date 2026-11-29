---
name: tracker
description: Обходит зашитый список URL с авиабилетами Москва → Нарьян-Мар, сравнивает свежие цены с прошлым прогоном из репозитория tracker-data, показывает только значимые изменения по правилам KNOWLEDGE.md и сохраняет прогон через GitHub MCP как YYYY-MM-DD.json. Используй, когда нужно проверить цены по всем источникам сразу («запусти трекер», «проверь цены», «что изменилось в ценах»). Отправляет сводку в Telegram после сохранения прогона.
---

# tracker

Запускает один прогон трекера: проходит по всем отслеживаемым URL, для каждого получает цену и собирает результаты в одну таблицу.

Запуск — одной фразой, например «запусти трекер». Ссылки перечислять не нужно: они зашиты ниже.

## Отслеживаемые URL

Ниша и правила цены описаны в `docs/niche.md`. Список URL для обхода:

| # | Сервис | URL |
| --- | --- | --- |
| 1 | Aviasales | https://www.aviasales.ru/search/MOW3012NNM1 |
| 2 | OneTwoTrip | https://www.onetwotrip.com/ru/f/book/61~eJyNl7nv7Vqe1e_v3lfQekKt7pKQqkoIilJLVD_3leepovLx8fE8HM-2kK48z7N9PIiIqMJOkJp_oSNE2FGriIAUiYSIPwEJCUTCeaIJiCgn24klr72_e63P-v6_kT_9HYK4nGmJutaSdnf6jxnGS17cHutQjUTuc-ToHM1ajBMakNa2-4DmpgTeiEROWnUmx3W-7XAjc20lcN6Tp2R9fxnElMw6EVIr_EQJDCZDZdSX-ObBGQ8-sXyyNuAqi-VpWRkcEdMYaB5uv8y055ldDhmpulz4RVzxXQiQy6f7THz1z9E_sITKMOMkIHepDeXCbQotM1upm1zHolqXnHM9jkOnKU-MAJrfkRj2lLObkNDHYFbrnqMCFPppezs7rxVW32jZrSNKxipVYA6Shcu7Zy4jpuAEW_XZfr8tJoyJ-zIhsWVcz8eIxnzdAFIYB5istZVvtHEM4FmNCi1ISwWX2inxMu_ZDU4mRctwfhaHhPeyVbZrZAS0zV3EZq37lJ2HogUE-tgoMZovvZVBQa7rlIGKCEl6VY9pAIqzGErl7LHEsmcQnJS2TD0ZxT4wXcXm19jJZNYQKyI_9We9-LrGpsUQQ_5Lpqd7n8ygJjYipzy74JkmuZxpe2tXqpqaxjBFi6M_lZIkm3yU6wkauAfAV6DaMPzYlhJ7sl50Iz0Lf2Q3Tbure2uMbhpgj2YQh5HOuMaP2aA-JwjugVOg5JaX0Ic6AZ47vyKMeo9Gih4b7CplQHPRyKcGzp4Yd5p-qESFSOnJapUGVKuNIUfd5q7YujLCPJsou6BhxDD3XY0M6U4dxQKzDVYoHaXGQOm7-LrEkH6zbPvJd1DEsxel8jZ1qSFWluCLVWAmkmgU8c74sfB8jhWIQKf4XitWfZJFeI5-RYA31rdEwdSPXE2udidYj5svMz3EGiiLFRnLc7EmyPO0u-LejNtLc3FWo3oBSiWE3UxTFFhUbYRof1ziIKQaMQYVvpJa7J7K885PVIBgshioG_YqwKQXXCMjtkfr3_JLj4utKpHFcDulqlBvnAk8E5lU7l3_6WvkIgVQXPZ5S8jB5ho18hBlma1R5jY7QME9TihWVvIl53BkPnrqKhkoDDAhotfDDqQGBwMDEpkdud9rrb5iLzhDoK98CE9UPn_h-3N8jntBps-ylYow60fJSulpp0aI7vYmzKzHoyiFulFDmcmT8WkPUYjfc6DWTxSPGjEpNcD1y1HkHvfsYb5eDyXkw9VGh-FFrDAC6dpC6fijyAMHEF5PWeQyFbYJ85YUmNtSy0LmpEPCIK8jwUieF3B11rJy9b1mNLhtKGZML9A35T13ReBe5wS67AQBV4MP-ZHfPoU1gejkPlDOuA2NNmXLya2c32Yo31goFUb3W7tyr9lrqpENaQjBrkXPXIdE7t4AHAFpV--NRvaWoFlHYpdnN8TtwlyDXrNPF58gCQSWG8bZDbRtWKd6c4Bj0K7cTRExwc0MMsHFBW_e8VeiDZU5PaiDAh_X5QvUSItdxnYvBi1nP5gUT2sWtdjJDT9rgZalnO2uo1lW6gCcWDqze1vfSK50laRzOYyjrUNTn_kY3sl9qgtzPoXrGE_pvtkEbPPv7cgIClNUaUQUkViuwccDDsNQBK_KKj0ia1Ufbzv27PSUiM6tFVoZeTj0DNkhhj1yc0cRLso3tCQ_e6gKMTmi7hm_ptWwBoi1n_f7RvaymkNDSxlMzSTgaR66udZ09DRu8Uo8lHroGzB_KXKBp1oAPyv7ssiHFUpQwIA5c9lZv1qFq6snTlBxM3EbhhmuUHXS_DDvDYcKV3uhdVk9SQfnCVIO08fZbTLplZko9MjV1V4J8jTMgkGsjFTGCUaxSjvHVu4KztKrHXPXDOf4DG2fxKCpDQ0xV0h-qmhX5mP81EmhEqoSmNddvbmK9LCfXagsNUKhp1YAaTITZk5IoWTnk9vpEmG11ukyFFZXbs-3HuBWc0wjBYxNnlsHcVmUtY3EttIaBcbTMzxX87rOhrw9GGCiTewlqmEYGtWuAbmcZD0CXDY-kyFczcqzfl9notCRRz0GIQdfurGGhYdYM4M9Eoa9KnnMJJECZ7TJb9fmOlEWYx26nfQ8k0Jd9-ZTIbQxyqX45Rxco3b-zFoaSl9TNOzh8tzc0QSJlKRfDpz2dwhxH9t1t1QpQTVkJBtlK1k70QBn0yXTdw3HuuPxcgePSsh8YkZCF6ybDAnsQziZLCrCKGYAU-PDXhTVwtnqK4VXPAaIbB5o4OBJsYNkEJe4aaCk7ng6GMsGcQrsW83P2un5EGEKFGNabYB6ru54IzegMkfTyHDm4CkZN1lYvfNcEah_uos3w9TqTRzTuBl89hT04InAp5DCrOPXnuepCfk4o5E5tE49BhpGPbCRWqpeD_tjYuBqsN82b5SzTrAbsii2FCEW0-CdlkLFd0zzBWtRAvRaGP5UEx8VClZHAMBMptW561Zt9tyObDK61cEmCNoTiqITSbT1IfTAgbXrXnhgXeeTCTz8Ttbg8FhQeJS2F_xgJbeC0NGYTl4okxqheVhW1rygssttCF3Ng0HaZfDaRPEdwfnr0hDerlO_tem7OTkCiijrjhYPoagB_aGAe1nNITRvLJ2-svGOTBbtRJuOsY8wt_bWguND1vVc4cB5Umx5hbQbCoKZVctp7YmedXkzrm2hH87wo7w1RGjzIX6qOSAaOjTyBb3NE7DLxI1RlZ3sHRxLt7MXIe7xEFBsE3vwEbUK3L420KBeuhfO5hwJp8FSZWGZjMovgXqkTF_dJ42xZpa4I5GDmBE02aenbSPTy1UQx7wgRyd0xBd233d8cit-XInd25-n7pR003iv3l31awN8-m6bNOs79ybmD4_aXul7np15a7n2MTcowjm-64-WeezUi6yjxG9sR8C4gAj929pw_IGYaowf8FC4d2hmioi32feYPmUlhbtsJ1TmWBvoTZB3i-CeYmAZ_DTLPK2NIQPeohwbT656svNii4GXCDhEaooi6nc-8FbAv72IJ6jsb6ra4fCVj-tNYzmr354QOSDTmSUgVmVHuqSTSGszGgj8tQwIwb5wH1CEc_Yih8KK02ZspYJT-bTWVj3v7K5zxspVyURgHKS_obnBVYm1zt1ejmZ83m92wZaHcM9HAA0BxDPgCbrRK5n11QZAPn8wM4C1uphJxF2C7U14DoPASQ9ESDpEe88R4z0HFsqhlzCjcpFDC_wwRy-ir8WWF5CEfSbzDo9Dn5cnhCNcmKr6uCDn1uRoplaTzs0RT2xkcHhKlull1Ek8L53V3IXgVeA1WriO17ZqV0cXuaS0i-aJodTv0EjZ_RQ2SLFV1qYxV6uYkMMmHPNcbKEl6TQ5tpZfbHhem0mqm9HC3g5D0AsbTQyUwX7zW2FtNXmvnYfWCOmd40TLfIWaQZcjcQp7LgVSPjY3_bmojf6galViaPv2LAqzJfAiMTE7T_k1o7uOTaXWB9H4JXHopew2WuBc7aONhogGQlOmRN2wgwXUoegKuO5Uu0gKyRQwomrDcmw0-H2kJ53JbkY1z2oVN-Pu8CbI-fh18RIwXuLhN9OWP0UrilSsnBQq1cybxU-8_HSY1gBMVRtX27HjgWZ4bR2kPJNTQwV39gXbxxxWdsm4UYpLMKC7IpK08Pho6Fw_E-95va9e6tS5EtQukmOlZUShZrMGOgEMBsYEXIbdXe7mU5ya5nrUMq--e1FfKM45MpVSEnkY2-6jaTitLgfCkuVnR9zeYWaK4DN9tp2aJIgopwSvHoR8TeBhiAQHUMq8JVsbk9NAB42evSAQJElpvBOAxwsFbfTGPZR2rPH27bk1_sbP-gWc7WssMToSMnTdU6yQPGkXSBcPZmWd7NWCG9jOALl1lLUSEmh2BZvD_Xjv6cddQiiu6qDzZvVWd7S08FTNNlfTyVChmr7BrBccxxUUIzoElzDM-oYrucufI3eP50ejt0_GJvUO3q0UREIoCVEYFLWYx5OTdaVjSxkVeQpX4G8YC9llxiRnNajOUN3cUnS1m-a9qflY6sQjvZ4Oc7_QtTozDcKZp61q1p7VKzYqUw4iPTyGZZGfW43FMUt4iu5OZgCaR83mFIRzEV1JrJMZOTU5JDfKlkMZ7vwSVjDXPsFrIfI3kvWyeK66nr7QdyGJgeGSceC0IXLR8nisJp9UYfA6iKOqCeUIyqfCemIp9rHtFDW8CfbhkBJotoozTehzXhZM9LO6xg0NNZTlmBiLbaRWxNtNSpi7Bzr38EHaN9yi_Bxz4XGPnpE76nrfUeTKZ75H9RnSQ-EBORS_KUYSMBLY-IDYIRsL7kq4jWIWTTeI01b89S79hi_jHbtU94daH1yCL6y83EwcQTMBkF-gm2d7IeazWhojro635xJiLby0hmgpLUfN6siDmhxWBHZf3OqRFGefeBFgCdjrnjkHKAeZFBy0mWQDaLuu24IdyD-fJXTAiaXi9GvNB8lTodQ3IWvkpRKxI-1xuNjtCQo952McIz4WIVLa4FaFrUxEz9vSLKCmCniJn1TFLd7aHPC8ZJVfaSRTRnHRcE-yIEWmuKKbVhuoaBhWwEKZsyPzqYRMlGFq_RjWsYMAaX2aOrNs8WL6fvBcd6-5v6KdakX-ZgeWcygoOJLygKmlB7BCvGfjY-2T_Caj3myJVHUe6BJgrKKh15xvkjeG8ZxBXAgx1wSxx2149LoGGU0JYf1WkzIrmXmHown5kl57J4sN6K3OsHL9DgDJtcM7qE1xDmwCwrEdhpcRlRTIkCFEV6Xd7vMP7NFJmyPmLVQ98_iozzMMKv99LowGMRELd-Q7uV-kslQTnl2MgxC50cfD_Vp6OGgd9B5X5hXD9l3YrhC4d-GEJBybRK-GlJoAUQXFkbrLQMd5SihrszTYINL-xDqcDE315qgv3wMjsdH7OL32hpW5VyJyzDNKayQSE56ZxJJrcUEUXoy03s_ozMMUDsNH3PIn_qSgMQ_xUUa7bFykSJp8sOsNIXvZdV5bTP3ux7XnKdDAXm-XwlPm4YhIvAcISMcCgYuhBWyY56SSrs7O2jYrCw97x9XKXRtr5RZUK7Ft17oM7OMGPgLjoKCMQPfbXL2IuNY3xe18DE2TLhSlx05wg8wxeOK7ByAFBXYW575A-15P60ykkDO-i195h6EpXa_0yQjDI2vBO8IS3tlzENSkkA25rV43aQezsuf1euSg0AikhPI898uSYamlep5WETIM6BjIK_GCu1zJpMtgq83KgRiX43azJy4bwRmRHzzWC4kkZzf_x6u9ufzdPh8OCFiBAjBpeCJ2sScda8ad1ZuFLFSs2DnaCXom0r72XltOU33bBgG2TOIWYJArtsCcJm-PxVDUWI1sl-u02DUsBXfDljSUeOgaqMZ8baopOtpWvKvJ0PUcGlvBUuT8PBWjc8bv_bUNOnC4UTOv7jx1FWP4cBOoNNTuJeqfhCrTjw3S6ZTTM6YpbWRBQ9usZjDHr5a3fIpS-8AViCBKBMh5ZKCurFIRp4wTYe-ShPXYgOu7mxQDzo87AAeFTG119qa9RNG1QnkHOjsL7ca9yXEZXDQJjQGwmoiImARySdaw2PYd_GWytgRmvh3gZiaoetPHRAqJzkZ_bA0kgL7ZKgFC4Wm9qJvEGuX-tmopcN_MndgrlyNvb8Jp4bQOwdKsV9jOy0nroGyWZ-m9qWFipaoRQRbSF4FiwWO-iWPDLpFxf03vGAqoi2pVmuKkkBO4HOor3ZEqxShXIDtV-7YWqhp2KfN8s4POS9naUkJTbM5gvS4WS4S9dymLeKbh4N-YWiRfqK5E9zd9RKUhSS_UQ2T0nuV-8mKOvW-GZ-ZnKBKQXNKlDjQWIbBkinlUXRTuyj50Ygm74c1vOVF-1CZH7bU86OLDMKq3U0685NApFbz7pWc-Vp1wYXaWWd2qspoDdnCwV5ayfZpC09zqC0bOk5ti5h4dokEc8B7XVOUxcn1cRrduOQGEPR4qZzqFHu3Y23fml7cWtmO20LQhi9gmpHro1jvxZUFUHo6vdQ1rtw_eCcc3g_ohsG0i6W82wGvpRtgDLV6TFXIDb88vciXO5bHMZGl4waCP9RH7tSGgALaIVv7isFR3LL5_WO_sP6aco0DClYJ3Da4fpLznIAm1jdzGdt2lmqyoi6K6fJ6Cm3GwSr6620W9CT4RhZt7mlZZlQ9kvlwBMw6mMeFpG-c1njEUy98DeAtMUDHag6QknNw8A0HF2xRT2znbrhoVNys_rE4Ub5UCo8EzF7oTk1yWjPqI8UCqPoUuv3dNbHCKp2YeFEGp-van81n2BDhqIqDfZQwBBKcbb-FkzaV0CGS8tZboOmH4Atu7nvnKdCgY7wceSpVtPCgxq58V5JaviEVCe0m4R8weQF20WSrFpX0OlSklSBF7eTpnRLgcSICD5XRDINE14S1TmgcZvVBYyzQTGq559vj9PXHnDGjnnq0JKNb7pYJgFyYHJMq68fShd_kb4XinrpgQM6GZICNY3h0ou7v0hYyidIc57Kx0LlFTwmlfyyyDK3-7IRJpWjxHI6la65LdBzYac_xOyZ4KQJ0PVOo-9smTSFES4SrMNrLbcZeD9tVDpZjHeQ2xJtyNvUq9y4mWMebsE0wYZVycqpzh1w3m_-LTr75HIRhRdU_T1B9-Av8F9BcQ8p8-olcVfR3hr0XWZ3OVfN33r8u_SF_J1-RbUqUIhFAETGAEQnwrqhQmaQTBEZhCYfpbVKUkjsE4gpAIhePf1ipt9vQrDBE0jhA0RVPf5qxA0Pe6zMnX4uu3ImmrlK13mWUqppXn4FbeNq7aGWxAjwGd5NX9xmvoebGijdi8dgisLB1UVEhT7xSp6IS7JNBO4r7plRK_rfRVDqwWck_mdf9227lvSbnCMEL85s8yFCUxNKO_xhFOf8USEvlK0zH8NXr_PQ1hcJ7m1O1LFCPmBxf-x4_v_-gtlIARFPrpdxCBQ7_4DqIw_FdfLFf_4Yscasjnu_Gb7wgKQ3_7IX3czQ84_A6Ccbz8dH0hUeF3H7__8pcf119__Or7X5qcqrvcN-Zhc-Y31gwMW_9mm6JhfXOMO2Nz__bjC2Swf_PxBTbY3_8hH_yHjw_uf3x8-pef_14yp9WL-uvPP__-y80y_vTT3z0__78vv_z0bz5_Cv_L_6MGRqG3GhiHoV_9KOSHL-_DRz6T5m--EDT820_SB2x-emtBYOhHLawp_e7jf_7ZX3787ee_-vj0h-pBIPlvPj7j8h8s579-_P3vf_JHn_7kbz__H2GOo7pE_7vPH3_1-dP_R178x8UwvK_wtyjdhzldxo_rHyi6x1n2N8MUWe6nwp98-tmnX37360_QJxH-1z_87F9h_W_NL6ZzC3_2ix-XP_93__3X_1z_X__5t__-4_d_9xb_9B_98IsvP__Jd3_8p__wl__4n_yzX__5P_0oP_1vE5I2wA?p=1%2C0%2C0 |
| 3 | Туту | https://avia.tutu.ru/offers/?class=Y&travelers=1&route[0]=491-30122026-5736&pin=aae7e20788432ac45ad498116e29b317-743716d32843551b9956c7e3d918237d |
| 4 | Ozon Travel | https://www.ozon.ru/travel/flight/search?Children=0&Dlts=1&Infants=0&ServiceClass=ECONOMY&dates=d2026-12-30&route=mownnm |
| 5 | Купибилет | https://www.kupibilet.ru/search?route[0]=iatax:MOW_2026-12-30_date_2026-12-30_iatax:NNM&adult=1&child=0&childrenAges=[]&infant=0&cabinClass=Y&v=2&is_direct_search=true&source=serp&currency=RUB&ticket=1798578000000-DP-6843_1798578000000-7R-691_smart&utm_source=direct&utm_medium=search&utm_campaign=tickets&agent=kup747&tag=searchru&search_id=d774c9d7-e783-4037-a3b8-420210ff2e02 |
| 6 | Т-Банк Путешествия | https://www.tbank.ru/travel/flights/one-way/MOW-NNM/12-30?children=0&source=share&infants=0&cabin=Y&flights=12-30-N4-2061_12-30-7R-691&adults=1&internal_source=share_from_form&baggage=0&composite=0 |

Чтобы добавить или убрать источник, поменяй эту таблицу (и таблицу в `docs/niche.md`, чтобы они совпадали).

## Главный сценарий

1. Зафиксируй время начала прогона — `run_at`, по московскому времени (ISO 8601, например `2026-12-01T10:15:00+03:00`).
2. Для **каждого** URL из списка, по очереди, сверху вниз:
   - вызови скилл **`extract-price`** с этим URL;
   - получи от него объект `{ regular_price, sale_price, has_credit }` и строку пояснения, если она есть;
   - запомни объект и пояснение вместе с URL и названием сервиса.
3. Когда все URL пройдены — собери таблицу прогона (см. ниже) и проверь JSON.
4. **До сохранения** прочитай предыдущий прогон из `tracker-data` (см. «Предыдущий прогон»).
5. Посчитай diff между предыдущим и свежим прогоном и оставь только значимые изменения по правилам из `KNOWLEDGE.md` (см. «Сравнение с прошлым прогоном»).
6. Сохрани запись свежего прогона в `tracker-data` через GitHub MCP (см. «Хранение прогона»).
7. После успешного сохранения отправь сводку (см. «Уведомление в Telegram»).
8. Покажи результат (см. «Что показывать пользователю»).

Порядок шагов 4 → 6 важен: если сначала сохранить, «последним» файлом окажется сам свежий прогон, и сравнивать будет не с чем.

**Каждый прогон — с нуля.** Для каждого URL `extract-price` вызывается заново и проходит все свои шаги, включая шаг оформления. Нельзя подставлять цены из прошлых прогонов, из более ранних сообщений этого разговора или «потому что недавно совпадало» — трекер нужен как раз для того, чтобы заметить, что цена изменилась.

### `tracker` переиспользует `extract-price`

Как открыть страницу, какой билет выбрать, где искать цену, как нормализовать число, что делать с капчей — всё это **уже описано в `extract-price`**. `tracker` эту логику **не дублирует и не переписывает**: он только перебирает URL, вызывает `extract-price` и собирает ответы. Если нужно поменять правила извлечения цены — меняй `extract-price`, а не этот скилл.

### Если источник не ответил

Ошибка на одном URL не останавливает прогон. Если `extract-price` вернул `regular_price: null` (ссылка устарела, капча, нет рейсов), запиши строку с `null` и коротко укажи причину в колонке «Примечание». Затем переходи к следующему URL.

В колонку «Примечание» переноси пояснение `extract-price` и в остальных случаях: «цена с багажом — тариф без багажа недоступен», «сертификат обойдён» и т. п.

URL обходи строго по одному — не открывай несколько сайтов параллельно.

## Таблица прогона

Результат прогона — одна таблица: **одна строка на один отслеживаемый URL** (товар), в том же порядке, что в списке. Это запись прогона: она сохраняется в `tracker-data` (см. «Хранение прогона») и по ней считается сравнение с прошлым прогоном.

Собери её в двух видах. Показывать пользователю её целиком нужно не всегда — см. «Что показывать пользователю».

**1. Таблица для чтения:**

```markdown
Прогон: 2026-12-01T10:15:00+03:00

| # | Сервис | URL | regular_price | sale_price | has_credit | Примечание |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Aviasales | https://www.aviasales.ru/search/MOW3012NNM1 | 23185 | null | false | |
| 2 | OneTwoTrip | https://www.onetwotrip.com/... | null | null | false | ссылка устарела |
| … | … | … | … | … | … | |
```

В колонке URL в таблице для чтения длинные ссылки можно сокращать до домена и начала пути; полный URL обязательно сохраняется в JSON-записи ниже.

**2. Запись прогона (JSON)** — тот же набор данных, строго в этом формате:

```json
{
  "run_at": "2026-12-01T10:15:00+03:00",
  "rows": [
    {
      "source": "Aviasales",
      "url": "https://www.aviasales.ru/search/MOW3012NNM1",
      "regular_price": 23185,
      "sale_price": null,
      "has_credit": false
    }
  ]
}
```

- В `rows` ровно столько элементов, сколько URL в списке, в том же порядке.
- В **каждом** элементе ровно пять полей: `source`, `url`, `regular_price`, `sale_price`, `has_credit` — даже если цена не найдена (тогда `null`, `null`, `false`).
- Поля `regular_price`, `sale_price`, `has_credit` копируются из ответа `extract-price` без изменений.
- Значения в примерах условные.

### Проверка записи перед выводом

Запись будут читать программы, поэтому битый JSON недопустим. Перед тем как показать результат:

1. Проверь JSON программно, если есть такая возможность: сохрани во временный файл и выполни `Get-Content run.json -Raw | ConvertFrom-Json` (PowerShell) или `python -m json.tool run.json`. Временный файл потом удали.
2. Если программной проверки нет — проверь глазами: нет запятых перед `}` и `]`, все строки в двойных кавычках, `null`/`true`/`false` без кавычек, в каждой строке пять полей.
3. Сверь JSON с таблицей для чтения: те же значения в тех же строках.

Если проверка не прошла — исправь запись и проверь снова. Не показывай непроверенный JSON.

### Итог прогона

Одна строка с итогом: самая низкая итоговая цена прогона и где она (берётся `sale_price`, если он есть, иначе `regular_price`). Сравнивай только строки без пометки «цена с багажом»; если самая низкая цена в целом оказалась с багажом — упомяни это отдельно.

## Предыдущий прогон

Выполняй **до** сохранения свежего прогона.

1. Получи список файлов в корне `tracker-data` через GitHub MCP: инструмент получения содержимого (`get_file_contents`) с `owner: nikita235656`, `repo: tracker-data`, `path: ""` (корень) или `"/"`, `ref: main` — для каталога он возвращает список файлов.
2. Оставь только файлы прогонов — имена вида `YYYY-MM-DD.json` и `YYYY-MM-DD-N.json`. `README.md` и прочее игнорируй.
3. Найди **последний** прогон: сортируй по дате, внутри одной даты — по номеру (`YYYY-MM-DD.json` — это номер 1, затем `-2`, `-3`, …). Не сортируй имена как строки: `2026-12-01-2.json` по алфавиту встаёт раньше `2026-12-01.json`.
4. Прочитай этот файл тем же инструментом и разбери JSON. Если в нём `run_at` позже свежего — что-то не так: сообщи об этом и не сравнивай.
5. **Если файлов прогонов нет** — это первый запуск: сравнивать не с чем. Пропусти сравнение и покажи полную таблицу (см. «Что показывать пользователю»).

Если чтение не удалось (401 / 403 / 404 на репозиторий) — сравнение пропускается, причина сообщается одной строкой, прогон продолжается.

## Сравнение с прошлым прогоном

### Расчёт diff

1. Сопоставь товары двух прогонов **по полю `url`** (не по номеру строки и не по названию сервиса).
2. Для каждого URL, который есть в обоих прогонах, сравни три поля: `regular_price`, `sale_price`, `has_credit`. Запиши каждое изменившееся поле: было → стало.
3. Для изменившихся цен посчитай итоговую цену (`sale_price`, иначе `regular_price`) в прошлом и свежем прогоне, Δ в рублях и Δ в процентах от прошлой итоговой цены.
4. URL, которые есть только в свежем прогоне, — «новые»; только в прошлом — «убранные».

На выходе — список изменений по каждому товару (сырой diff). Товары, у которых не изменилось ни одно поле, в diff не попадают.

### Правила значимости

Правила — **только в `KNOWLEDGE.md`** в корне проекта. Прочитай его при каждом прогоне и применяй к сырому diff как есть: пороги, трактовку скидки, рассрочки, пропавших цен и новых/убранных источников, порядок вывода. Не копируй правила в этот скилл и не придумывай свои — если правило нужно изменить, меняется `KNOWLEDGE.md`.

Изменения, которые по `KNOWLEDGE.md` незначимы (например, цена сдвинулась на 20 ₽), **отбрасываются** и пользователю не показываются.

## Что показывать пользователю

**Обычный прогон** (предыдущий прогон найден):

```markdown
Прогон: 2026-12-02T10:15:00+03:00 · сравнение с 2026-12-01.json (2026-12-01T10:15:00+03:00)

Значимые изменения:
- Лучшая цена: было 23 070 ₽ (Туту) → стало 21 900 ₽ (Aviasales)
- Aviasales — подешевело: 23 185 → 21 900 ₽ (−1 285 ₽, −5,5 %)
- Ozon Travel — появилась рассрочка

Без значимых изменений: 4 источника.
Сохранено: tracker-data/2026-12-02.json — <ссылка на коммит>
```

- Только значимые изменения по `KNOWLEDGE.md`, в порядке, который там задан. **Полную таблицу цен и JSON не показывай** — они сохранены в `tracker-data`.
- Если значимых изменений нет — одна строка: «Значимых изменений нет» (и строка «Сохранено: …»).
- Полную таблицу покажи, только если пользователь сам об этом попросил.

**Первый прогон** (прошлых файлов нет): покажи таблицу для чтения и итог прогона, с пометкой «Первый прогон — сравнивать не с чем», и строку «Сохранено: …».

## Хранение прогона

Прогоны хранятся отдельно от кода — в приватном репозитории **`nikita235656/tracker-data`**.

### Схема хранения

- **Один прогон — один файл** в корне репозитория. Имя — дата прогона по московскому времени (берётся из `run_at`):
  - первый прогон дня → `YYYY-MM-DD.json`;
  - второй прогон того же дня → `YYYY-MM-DD-2.json`, третий → `YYYY-MM-DD-3.json` и так далее.
  - Пример: прогоны `2026-12-01T10:15:00+03:00` и `2026-12-01T18:40:00+03:00` → `2026-12-01.json` и `2026-12-01-2.json`.
- **Файлы никогда не перезаписываются и не удаляются**: каждый прогон остаётся отдельным файлом.
- **Порядок прогонов** определяй по полю `run_at` внутри файлов, а не по сортировке имён (`2026-12-01-2.json` при сортировке по алфавиту может встать раньше `2026-12-01.json`).
- **Содержимое файла** — запись прогона в JSON ровно в том виде, в каком она прошла проверку выше: `{ "run_at": …, "rows": [ … ] }`. Без таблицы для чтения, без комментариев и пояснений, только JSON. Форматирование — отступ 2 пробела, в конце файла перевод строки.
- **Ветка** — `main`.

### Как записать

Пиши **только через GitHub MCP** (сервер `github` в `/mcp`). Не клонируй `tracker-data`, не используй `git`, `gh` или прямые запросы к API — запись файла через MCP сама создаёт отдельный коммит.

1. Определи дату `YYYY-MM-DD` по `run_at`.
2. Подбери свободное имя файла. Проверяй по очереди `YYYY-MM-DD.json`, `YYYY-MM-DD-2.json`, `YYYY-MM-DD-3.json`, … инструментом получения содержимого файла (`get_file_contents`) с `owner: nikita235656`, `repo: tracker-data`, `ref: main`:
   - файл есть → проверяй следующее имя;
   - файла нет (404) → это имя свободно, используй его.
3. Создай файл инструментом создания файла (`create_or_update_file`) — **без `sha`**, это всегда новый файл:
   - `owner: nikita235656`, `repo: tracker-data`, `branch: main`;
   - `path`: свободное имя из шага 2;
   - `content`: запись прогона (проверенный JSON);
   - `message`: `Run YYYY-MM-DD HH:MM MSK` (время из `run_at`).
4. Из ответа инструмента возьми ссылку на коммит (или его SHA) и покажи её пользователю одной строкой: `Сохранено: tracker-data/<имя файла> — <ссылка на коммит>`.

Названия инструментов зависят от версии сервера — если точных имён нет, используй инструменты сервера `github` с тем же назначением (чтение файла; создание файла). Никогда не передавай `sha` существующего файла — это перезаписало бы прошлый прогон.

### Если запись не удалась

- **401 / 403** — токен не видит `tracker-data` или у него нет права `Contents: Read and write`. **404 на запись** — неверный owner/repo или токен не выдан на этот репозиторий. В обоих случаях не пробуй другие способы записи: покажи таблицу и JSON, сообщи ошибку и напомни проверить токен и `/mcp`.
- **409 / 422 / ошибка про `sha` или «уже существует»** — файл с этим именем появился между проверкой и записью: возьми следующее свободное имя (шаг 2) и повтори запись один раз. Не перезаписывай существующий файл.
- Прогон без сохранения не считается ошибкой сбора цен: таблица и JSON всё равно показываются пользователю.

## Уведомление в Telegram

После успешного сохранения сформируй короткое сообщение на русском языке из отфильтрованного списка. Для каждого изменения оставь одну строку с названием источника и сутью изменения. Для цены укажи старое и новое значение и, если рассчитаны, разницу и процент. Сохрани порядок из `KNOWLEDGE.md`.

Если доступен агент `tg-summary` на Haiku, передай ему только готовый список изменений и требования к оформлению. Проверь сохранность исходных фактов. Если агент недоступен или изменил данные, сформируй сообщение самостоятельно. При пустом списке отправь «Значимых изменений цен нет». При первом прогоне отправь «Первый прогон сохранён. Сравнение будет доступно со следующего прогона».

Из корня проекта передай сводку одним аргументом в `python send.py "текст"` (или `python3`, если команда `python` недоступна). Передавай текст как аргумент процесса, без подстановки непроверенных строк в shell-команду. Скрипт использует `TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID` из окружения или локального `.env`. Не выводи эти значения. Если отправка не подтверждена, сообщи об ошибке и покажи результат сохранённого прогона.
