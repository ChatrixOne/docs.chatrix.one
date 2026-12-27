# Клиенти


Ако вече разполагате с регистриран профил в **Chatrix.One**, следващата стъпка е да инсталирате необходимия софтуер за комуникация. В случай, че все още нямате регистрация и желаете да получите такава, вижте раздел [Регистрация](../account/registration).

## Какво е клиент?

Клиент е приложението (софтуерът), чрез което използваме услугата. Важно е да знаем с каква операционна система работим, тъй като от това зависи какъв софтуер ще изберем. По-долу ще намерите списък с тествани и **100% OMEMO** съвместими варианти, според използваната операционна система.

## Инсталиране

Подробни ръководства със снимки: [Как да инсталирам и настроя приложение?](faq.md#как-да-инсталирам-и-настроя-приложение)

### :fontawesome-brands-android: Android

| Клиент           | Безплатен          |  Отворен код       | Линк                                                                |
|:-----------------|:------------------:|:------------------:|:-------------------------------------------------------------------:|
|Chatrix.One | :fontawesome-solid-check: | :fontawesome-solid-check: | [**Chatrix.One за Android**](clients/chatrix-one.md) |
|Conversations | :fontawesome-solid-check: | :fontawesome-solid-check: | [**F-droid**](https://f-droid.org/packages/eu.siacs.conversations/) |
|Conversations | :fontawesome-solid-check:         | :fontawesome-solid-check: | [**Google Play**](https://play.google.com/store/apps/details?id=eu.siacs.conversations) |

!!! tip "Съвет"

    В случай, че решите да инсталирате Conversations от свободния магазин [**F-droid**](https://f-droid.org), можете преди това да инсталирате едноименното безплатно приложение с отворен код от [официалната страница](https://f-droid.org/F-Droid.apk). По този начин, не само ще можете по-лесно да инсталирате и деинсталирате приложенията, но и ще получавате известие винаги, когато е налична нова версия.

### :fontawesome-brands-apple: iOS

| Клиент   | Безплатен          |  Отворен код       | Линк                                                                       |
|:---------|:------------------:|:------------------:|:--------------------------------------------------------------------------:|
|Monal | :fontawesome-solid-check: | :fontawesome-solid-check: | [**App Store**](https://apps.apple.com/us/app/monal-xmpp-chat/id317711500) |

### :fontawesome-brands-windows: Windows

| Клиент   |Безплатен           |  Отворен код       | Линк                                        |
|:---------|:------------------:|:------------------:|:-------------------------------------------:|
|Gajim | :fontawesome-solid-check: | :fontawesome-solid-check: | [**Gajim.org**](https://gajim.org/download) |
|**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [**GitHub**](https://github.com/processone/fluux-messenger/releases/latest) |

### :fontawesome-brands-linux: Linux

| Клиент   | Безплатен          |  Отворен код       | Линк                                         |
|:---------|:------------------:|:------------------:|:--------------------------------------------:|
|Gajim | :fontawesome-solid-check: |  :fontawesome-solid-check: | [**Gajim.org**](https://gajim.org/download) |
|**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [**GitHub**](https://github.com/processone/fluux-messenger/releases/latest) |
|Dino  | :fontawesome-solid-check: |  :fontawesome-solid-check: | [**Dino.im**](https://dino.im/#download)    |

### :fontawesome-brands-apple: macOS

| Клиент   | Безплатен          |  Отворен код       | Линк                                                                           |
|:---------|:------------------:|:------------------:|:------------------------------------------------------------------------------:|
|Monal| :fontawesome-solid-check: | :fontawesome-solid-check: | [**App Store for Mac**](https://apps.apple.com/us/app/monal-xmpp-chatting/id1637078500?mt=12) |
|Gajim | :fontawesome-solid-check: | :fontawesome-solid-check: | [**Gajim.org**](https://gajim.org/download) |
|**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [**GitHub**](https://github.com/processone/fluux-messenger/releases/latest) |
|**Beagle IM** | :fontawesome-solid-check: | :fontawesome-solid-check: | [**Уебсайт**](https://beagle.im/)|

### :fontawesome-brands-firefox: Уеб базиран

| Клиент         | Безплатен          |  Отворен код       | Линк                                                         |
|:---------------|:------------------:|:------------------:|:------------------------------------------------------------:|
|**Converse.js** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Уеб чат](https://chatrix.one/webchat) |

!!! info "Информация"

    Когато използвате уеб базиран клиент, операционната система е без значение. Единственото от което се нуждаете, е уеб браузър с достъп до Интернет.

### :fontawesome-solid-terminal: Терминал / CLI

| Клиент       | Безплатен          |  Отворен код       | Линк                                                                       |
|:-------------|:------------------:|:------------------:|:---------------------------------------------------:|
|**Profanity** | :fontawesome-solid-check: | :fontawesome-solid-check: | [**Profanity-IM**](https://profanity-im.github.io/) |

!!! info "Информация"

    Терминалният клиент **Profanity** е наличен за: **Linux, FreeBSD, OpenBSD, OSX, Windows и Android**[^1].

[^1]: Под **Android** това става чрез приложението [**Termux**](https://play.google.com/store/apps/details?id=com.termux).

[^fluux]: Ново приложение от ProcessOne, създателите на Ejabberd, софтуера зад **Chatrix.One**. **Fluux Messenger** криптира с **OpenPGP** (OX). Все още няма **OMEMO**, затова не може да чете съобщения, криптирани с **OMEMO**.

Списък с клиенти, за различни операционни системи, е наличен на официалната страница на [XMPP](https://xmpp.org/software/). Имайте предвид, че не всички клиенти са напълно съвместими с последните стандарти на протокола. Актуална информация относно съвместимостта на клиентите, с метода на криптиране **OMEMO**, е достъпна на страницата [**Are we OMEMO yet?**](https://omemo.top/)

Статията [Често задавани въпроси](/faq) е допълнителен ресурс, за потребителите желаещи да се запознаят с повече подробности, относно предлаганата XMPP услуга на **Chatrix.One**.
