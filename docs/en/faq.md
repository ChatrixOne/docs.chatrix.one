# Frequently Asked Questions


In case of technical problems, as well as if you need help in connection with the use of **Chatrix.One**, you can send an inquiry in the form of an email or **XMPP** message to an administrator. Please first check if your question has not already been answered in the lines below. Thanks!

!!! info "Information"

     To work with the built-in search engine :fontawesome-solid-magnifying-glass:, you can use the following hotkeys:

     * ++slash++ ++f++ ++s++ - enable search mode
     * <kbd>↓</kbd> <kbd>↑</kbd> - next, previous result
     * ++enter++ - select result
     * ++esc++ - disables search mode

## Would you describe the service?

**Chatrix.One** is a Bulgarian server offering free communication based on the **XMPP** protocol. You can send messages, emoticons, photos, voice and video messages, location and files. Voice and video connection are also available.


## What is **XMPP**?

!!! info "Information"

     **XMPP** - **Ex**tensible **M**essaging and **P**resence **P**rotocol

The easiest way to explain the principle and advantages of the **XMPP** protocol, is to compare it to email as a service. If you want to create your own email address, it is enough to choose a provider (server) and register a profile (account). For example, in *yahoo.com*, *gmail.com*, *hotmail.com* or another. The name of your chosen profile together with the address of the provider connected by the symbol :fontawesome-solid-at: forms your email address. For example *james@yahoo.com*. From now on, you can exchange emails with users registered on different servers without a problem. A user of *yahoo.com* can write an email to user(s) of *gmail.com* or any other provider. This is possible because providers exchange messages with each other without the user being involved in any way. The advantages are obvious. Users are free to choose their provider and yet anyone can communicate with anyone. Sending messages requires nothing more than an email account with any provider and a recipient address. **XMPP** also works on a similar principle. You choose a server and get the freedom to communicate with users from other servers. In addition to being able to create multiple accounts with one provider, it is also possible to create multiple accounts with different providers. Whether it makes sense is another matter. It is possible for the **XMPP** service to be limited only within an organization's internal network. Direct access via the Internet to such a server is not possible. Communication takes place only between employees and if they are connected to the internal network, either directly or via [VPN](https://en.wikipedia.org/wiki/Virtual_private_network).

The diagram below shows the working principle of **XMPP** communication.

```mermaid
flowchart RL
     subgraph INTERNET
         subgraph Users of Chatrix.One
         CHATRIX[(<b>XMPP</b> Server <br><br> <b>chatrix.one</b>)]
         a((User A)) <-.-> |5222| CHATRIX
         b((User B)) <-.-> |5222| CHATRIX
         c((User C)) <-.-> |5222| CHATRIX
         end

         subgraph Users of abc.tld
         ABC[(<b>XMPP</b> Server <br>fa:fa-server<br> <b>abc.tld</b>)]
         d((User D)) <-..-> |5222| ABC
         e((User E)) <-..-> |5222| ABC
         f((User F)) <-..-> |5222| ABC
         end

         CHATRIX <====> |5269| ABC

         subgraph Users with more than one profile
         g((User G)) <-..-> |5222| CHATRIX & ABC
         h((User H)) <-..-> |5222| CHATRIX & ABC
         end
     end

     subgraph INTERNAL NETWORK
     LOCAL[(<b>XMPP</b> Server <br><br> <b>local.net</b>)]
     i((User I)) <-.-> |5222| LOCAL
     j((User J)) <-.-> |5222| LOCAL
     k((User K)) <-.-> |5222| LOCAL
     l((User L)) <-.-> |5222| LOCAL
     m((User M)) <-.-> |5222| LOCAL
     end
```

!!! quote ""

     **Fig.1** Model of **XMPP** communication.

     - Communication in a local network is isolated from the servers with public access in the Internet space;<br>
     - Client-server communication (**c2s**) takes place on port 5222;<br>
     - Server-server communication (**s2s**) takes place on port 5269;<br>
     - Subscribers can have more than one profile, both with one and with several **XMPP** providers.

### Terminology

| Term                                | Meaning                                                |
|-------------------------------------|--------------------------------------------------------|
| **MUC, Room, Chatroom, Conference** | Group chat, Channel or Multi-user Chat                 |
| **Occupant**                        | Participant                                            |
| **JID**                             | Address or XMPP address                                |
| **Roster**                          | Contact list                                           |
| **Avatar**                          | Profile picture                                        |

### More information about the **XMPP** protocol

- [**XMPP** for Beginners: Choose an App and Start Chatting](https://blog.chatrix.one/en/posts/xmpp-communication/)
- [**XMPP Providers**](https://providers.xmpp.net/about/)
- [**Wikipedia**](https://en.wikipedia.org/wiki/XMPP)

### Lists of free **XMPP** servers

- [**Jabber.at**](https://list.jabber.at/)
- [**XMPP Providers**](https://providers.xmpp.net/#category-a)


## Where can I find public rooms to join?

A list of public rooms with free access can be found on the [Search Jabber Network](https://search.jabber.network) page.


## How long has **XMPP** been around?

The protocol was born in 1998, but it actually started functioning as a platform in 1999. The history is available on the official page of [XMPP](https://xmpp.org/about/history/).


## Who uses **XMPP**?

The protocol appeared in the world back in 1999. For a quarter of a century of history, it can safely be said that it has stood the test of time. Today, **XMPP** is used by a large number of corporations, which is due to its stability and reliability.
More prominent organizations that use **XMPP**, or used it in the past:

| Organization | Daily Active Users | Messages per second | Messages Daily |
|:----------------------------:|:---------------- ----------:|:-------------------:|:-----------------:|
| :fontawesome-brands-google: Google (in the past) | ~ 2,000,000,000 | - | - |
| :fontawesome-brands-apple: Apple | ~ 500,000,000 | - | - |
| :fontawesome-brands-whatsapp: WhatsApp | ~ 2,000,000,000 | - | ~ 100,000,000,000 |
| Nintendo | ~ 34,000,000 | ~ 600 | ~ 2,000,000,000 |
| League Of Legends | ~ 27,000,000 | ~ 11,000 | - |
| FORTNITE | ~ 300,000,000 | ~ 400,000 | - |
| ZOOM | ~ 200,000,000 | - | - |
| :fontawesome-brands-github: GitHub | - | - | - |
| :fontawesome-brands-facebook: Facebook (in the past) | - | - | - |
| GMX | - | - | - |
| Orange | - | - | - |

For more details, see [RST Software](https://www.rst.software/blog/22-companies-using-xmpp-and-ejabberd-to-build-instant-messaging-services) page.


## What does the **XMPP** network look like?

An example visualization of the **XMPP** network is available on the [XMPP Network Graph](https://xmppnetwork.goodbytes.im/) page.


## What is **OMEMO**?

**OMEMO** is end-to-end encryption for **XMPP**. It is based on the *Double Ratchet* algorithm, also used by Signal: the keys change with every message, so even if one key is compromised, the rest of the communication stays protected. Messages can be read only on the devices of the people in the chat, not on the server. Additional information about the method can be found on [Wikipedia](https://en.wikipedia.org/wiki/OMEMO) and on the **Conversations** website under [OMEMO](https://conversations.im/omemo/). The protocol was audited by [**Radically Open Security BV**](https://www.radicallyopensecurity.com/); the results are available on [**Conversations.im**](https://conversations.im/omemo/audit.pdf).


## How can I register an account?

Full information about registering a **Chatrix.One** account is available in the [Registration](/en/account/registration) section.


## Which client do you recommend?

I use **Gajim** under **Windows** and **Linux**. For **Android** I use **Chatrix.One**. Both clients are 100% **OMEMO** compatible and open source. I can't comment on **iOS** as I've never had a device running this operating system.


## Where can I download a client for my operating system?

Detailed information about the clients available for working with **Chatrix.One** depending on the operating system you use, can be found in the section [Clients](/en/clients). For your convenience, the download links are also posted in the lines below.

=== ":fontawesome-brands-google-play: Android"

     | Client | Free | Open Source | Link |
     |:-----------------|:------------------:|:------------------:|:-------------------------------------- ------------------------------:|
     |**Chatrix.One** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Chatrix.One for Android](clients/chatrix-one.md) |
     |**Conversations** | :fontawesome-solid-check: | :fontawesome-solid-check: | [F-droid](https://f-droid.org/packages/eu.siacs.conversations/) |
     |**Conversations** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Google Play](https://play.google.com/store/apps/details?id=eu.siacs.conversations) |

=== ":fontawesome-brands-apple: iOS"

     | Client | Free | Open Source | Link |
     |:---------|:------------------:|:------------------:|:------------------------------------------------ -----------------------------:|
     |**Monal** | :fontawesome-solid-check: | :fontawesome-solid-check: | [App Store](https://apps.apple.com/us/app/monal-xmpp-chat/id317711500) |

=== ":fontawesome-brands-windows: Windows"

     | Client |Free | Open Source | Link |
     |:---------|:------------------:|:------------------:|:-------------------------------------------:|
     |**Gajim** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Gajim.org](https://gajim.org/download) |
     |**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [GitHub](https://github.com/processone/fluux-messenger/releases/latest) |

=== ":fontawesome-brands-linux: Linux"

     | Client | Free | Open Source | Link |
     |:---------|:------------------:|:------------------:|:---------------------------------------------------------: |
     |**Gajim** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Gajim.org](https://gajim.org/download) |
     |**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [GitHub](https://github.com/processone/fluux-messenger/releases/latest) |
     |**Dino** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Dino.im](https://dino.im/#download) |

=== ":fontawesome-brands-apple: macOS"

     | Client | Free | Open Source | Link |
     |:---------|:------------------:|:------------------:|------------------------------------------------ ---------------------------:|
     |**Monal**| :fontawesome-solid-check: | :fontawesome-solid-check: | [App Store for Mac](https://apps.apple.com/us/app/monal-xmpp-chatting/id1637078500?mt=12) |
     |**Gajim** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Gajim.org](https://gajim.org/download) |
     |**Fluux Messenger**[^fluux] | :fontawesome-solid-check: | :fontawesome-solid-check: | [GitHub](https://github.com/processone/fluux-messenger/releases/latest) |
     |**Beagle IM** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Website](https://beagle.im/) |

=== ":fontawesome-brands-firefox: Web"

     | Client | Free | Open Source | Link |
     |:--------------|:------------------:|:------------------:|:---------------------------------------- ---------------------:|
     |**Converse.js** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Web Chat](https://chatrix.one/webchat) |

=== ":fontawesome-solid-terminal: CLI"

     | Client | Free | Open Source | Link |
     |:-------------|:------------------:|:------------------:|:-------------------------------------------------- ----------:|
     |**Profanity** | :fontawesome-solid-check: | :fontawesome-solid-check: | [Profanity-IM](https://profanity-im.github.io/) |


## How do I install and set up an app?

Our blog has step-by-step guides with pictures. They take you from the registration to your first encrypted message:

- **Conversations** (Android) - the best-known **XMPP** app for Android: [Conversations on Android](https://blog.chatrix.one/en/posts/conversations-guide/);
- **Chatrix.One** (Android) - our own app, built on **Conversations**. For the installation, see [Chatrix.One with Obtainium](clients/obtainium.md), and for what we have added, see [Chatrix.One for Android](https://blog.chatrix.one/en/posts/chatrix-one-android/);
- **Monal** (iPhone and iPad) - encrypts your messages by default: [Monal on iPhone](https://blog.chatrix.one/en/posts/monal-turorial/);
- **Dino** (Linux) - a simple app that can also make voice and video calls: [Dino on Linux](https://blog.chatrix.one/en/posts/dino-tutorial/);
- **Gajim** (Linux and Windows) - you turn on encryption yourself, and the guide shows how: [Gajim on Linux](https://blog.chatrix.one/en/posts/gajim-tutorial/). On **Windows**, install **Gajim** from [Gajim.org](https://gajim.org/download) and continue from Step 2.

Not sure which app to choose? Start with [XMPP for Beginners](https://blog.chatrix.one/en/posts/xmpp-communication/).


## Can I have multiple accounts registered on different servers?

You can have as many accounts as you want, both on one and on different servers. It is even possible to control them from the same device. You will only have to log in with each individual account separately in the settings of the software you are using. Please note that registration of more than one account per user in **Chatrix.One** is not allowed. For more information, please read the rules in the [Terms](/en/terms#they-are-forbidden) section.


## Which clients support **OMEMO**?

Clients with 100% OMEMO compatibility:

- **Chatrix.One**;
- **Conversations**;
- **Converse.js**;
- **Dino**;
- **Gajim**;
- **Monal**;
- **Profanity**.

The ones listed above have been tested with the exception of **Monal**. A detailed list of clients and their compatibility is available at [Are We OMEMO Yet?](https://omemo.top/).


## How do I know if I'm using  **OMEMO**?

If messages in **Conversations** are accompanied by a *"checkmark shield"* indicator :material-shield-check:, this is a sure sign that the communication is **OMEMO** encrypted.

In case you are using **Gajim**, there are two possible scenarios:

- :material-shield-half-full:{ .green} - A green colored *shield* symbol next to the date and time of the messages which is half colored. It means that the communication is **OMEMO** encrypted, but the device you are communicating with is not verified. In other words, you have made a so-called *blind trust*;
- :material-shield:{ .green} - A green colored *shield* symbol next to the date and time of messages that is fully colored. It means that the communication is **OMEMO** encrypted and the device you are communicating with has been verified and added to the list of trusted devices.

The situation is similar for all other applications.

!!! warning "Caution"

     In case the messages are **not** encrypted in **Conversations** they will be written on a red background. In **Gajim** you will see an unlocked padlock with an orange `!` symbol on it. It is located to the right of the ribbon in which you are typing.


## Can I use another encryption method?

You can also use **OpenPGP**, but I recommend that you familiarize yourself with the possible security issues of this method first. For more information see the module page - [XEP-0027: Current Jabber OpenPGP Usage](https://xmpp.org/extensions/xep-0027.html) and specifically the [Security Considerations](https://xmpp.org/extensions/xep-0027.html#security).


## Can I use **OTR** encryption?

Support for the **OTR** encryption method has been discontinued due to its vulnerability to [Man-In-The-Middle](https://en.wikipedia.org/wiki/Man-in-the-middle_attack). For more information see the module page - [XEP-0364: Current Off-the-Record Messaging Usage](https://xmpp.org/extensions/xep-0364.html) and specifically the part [Security Considerations](https://xmpp.org/extensions/xep-0364.html#security).


## Is the voice communication encrypted?

Yes, always. Calls are encrypted with **DTLS-SRTP** directly between the devices, even without **OMEMO**, also when they go through the server's relay (**TURN**). If you use **OMEMO** with the contact, the call keys are additionally verified with **OMEMO**, so nobody can get in between, not even a server. **Chatrix.One** and **Conversations** then show a green *shield with a checkmark* :material-shield-check:{ .green} in the upper left corner of the screen. **OpenPGP** is not used for calls.


## Is the video communication encrypted?

Yes, in the same way as voice calls: always with **DTLS-SRTP**, and with **OMEMO** also verified. See [Is the voice communication encrypted?](#is-the-voice-communication-encrypted)


## Can I communicate with contacts outside of **Chatrix.One**?

Of course! I respect the freedom of users and in no way want to keep them locked up.


## How to recover a forgotten password?

If I don't know you personally, you will have to remember it. Otherwise, register a new account. The password is the only way to verify that you are the owner of the account.

!!! tip "Tip"

      Next time, use password management software (**Password Manager**). I would recommend [Bitwarden](https://bitwarden.com/).


## How do I change the password?

Check in the profile settings section of the app you are using. For example:

- **Gajim**

`Avatar Picture` → `General` → `Login` → `Change Password`

- **Chatrix.One** and **Conversations**

`Home screen` → `⋮` → `Manage accounts` → `Select the account` → `⋮` → `Change password`

For other customers, the procedure is similar.

You can also change your password using the online password change form [here](/en/account/change-password).


## Is two-factor authentication supported?

[Second Factor Authentication](https://en.wikipedia.org/wiki/Multi-factor_authentication), also known as **Multi Factor Authentication** (**2FA**, **MFA**), is currently not integrated into the **XMPP** service offered by **Chatrix.One**. Authentication is done with username and password only. It is for this reason that I advise you to be judicious in choosing a password. Advice on choosing a password can be found in the [Registration](/en/account/registration) section.


## Can I delete a profile?

Yes. The steps are similar to changing your password. In the account setup section, you have an option to delete it. For mobile apps, tap and hold on the profile itself. You will see a delete option.
You can also delete your account using the online form [here](/en/account/delete-account).

!!! warning "Warning"

     Not all applications delete the profile from the server! In **Chatrix.One** and **Conversations**, tick **Remove account from server** when you delete the account. Without it, the account is only removed from the app and stays on the server. For other apps, check their instructions.


## Are there any rules I need to follow?

Of course. There are rules and they are mandatory for everyone. Please familiarize yourself with them in the [Terms](/en/terms) section.


## Do I have to write only in Cyrillic?

You can write in any language you want, as long as you follow the [Terms](/en/terms) for using the service.


## On how many devices can I use the service?

Up to 10 at the same time (see [Account options](/en/status#account-options)). Keep in mind that adding each new device leads to a loss of trust in your correspondents. In other words, they will have to trust you again, either by "blind trust" or by scanning a [QR](https://en.wikipedia.org/wiki/QR_code) code from the screen of one of your active devices.


## What does **Blind Trust** mean?

In short, it's a way to trust a device owned by the person you're communicating with, without being 100% sure that it's really them on the other end. The most secure way to trust is by scanning the **QR** code from the screen of a device owned by your correspondent. It is enough to scan only one of the devices. You'll notice that the more devices you own, the more complex the **QR** code becomes. This is because it contains the IDs of all the devices on your account. Detailed information can be found in the publication **Blind Trust Before Verification** by **Daniel Gultsch**.


## Will I know if the other side got the message?

Yes. In **Chatrix.One** and **Conversations**, a symbol appears under every message you send:

- :material-dots-horizontal: - The message is waiting to be sent (no connection);
- :material-check: - Your server has received the message;
- :material-check-all: - The message has reached your contact's device. In a group: the group has received it;
- :material-check-all:{ .green} - Your contact has read the message (**Chatrix.One**).

When your contact opens the chat, a line *"Ivan has read up to this point"* also appears under the last message they have read. In **Conversations** the checks do not turn green: only this line shows.

!!! info "Information"

    Your contact's app reports that the message was read only if:

    - you are in their contact list;
    - **Read receipts** is on in their settings (it is on by default).

    Other apps, such as **Gajim** or **Monal**, may show this differently.


## Will I be able to correct wrongly sent messages?

Yes, you will be able to correct the last message sent, which will be reflected by the appearance of a :material-pencil: symbol next to the date and time of the relevant message.


## Will I see if the other party is writing to me right now?

Yes. You will see a message like *"John is typing..."*. Accordingly, there is also a message if writing is suspended.


## Can I block notification of whether I'm writing or not?

Yes. Look in the application settings, section **Privacy**.


## Will others know if I'm online?

Yes. Check if you have enabled this option. This is usually done from your app settings, **Privacy** section.


## If I upload the wrong file or image, can I delete them?

You can, but only from your device. From the server and devices of other users, this is impossible.


## Can I create rooms?

Yes. You can create rooms and invite friends to a shared chat.


## What is **Shared Roster Group**?

In short, it is a list of shared contacts. They can be useful in different situations.

- Corporate environment;

!!! example "Example"

    Imagine that *Alice* is hired by the marketing department of *Company X*. It will be useful for her to automatically receive the contacts of other colleagues from the marketing department the first time she logs into the system. For the rest of the marketing department, it also makes sense to get *Alice's* contact on their lists as soon as her profile is created. Likewise, when *James* from accounting department is fired, it makes sense that he would disappear from the contact lists of all other accounting employees.

- Academic environment;
- Social network applications;
- User **IM** services;
- Wherever it is important to build and manage small communities of users.


## Can I create a **Shared Roster Group**?

No, but if you contact me I can create one. This way, there will be no need to invite all the members separately. The group will be immediately visible in the application to everyone included in it. For connection, it is best to send an **XMPP** message to an administrator.


## Why am I not receiving notifications on my mobile device?

=== ":fontawesome-brands-android: Android"

    Battery saving probably stops the app's connection in the background. **Chatrix.One** does not use Google push: the app keeps its own connection to the server, so Android has to let it run in the background.

    !!! success "Solution"

        Turn off battery optimization for the app. **Chatrix.One** and **Conversations** warn you themselves with **Battery optimizations enabled**: tap **Disable** (or **Next** in the dialog) and allow the app to run in the background. Some phones have their own extra battery settings; allow the app there too (see [Don't kill my app!](https://dontkillmyapp.com/)).

=== ":fontawesome-brands-apple: iOS"

     - Notifications for the app are turned off.

    !!! success "Solution"

        Check the notification settings of the app and of iOS (**Settings → Notifications**). If there is still no result, try the **Monal** app.

     - The battery is dead or you have activated battery saver mode.

    !!! success "Solution"

        Charge the battery and turn off the battery saver mode.


## Why can't I send messages?

In case you cannot send messages to a particular user (subscriber, contact), it is likely that he has been offline for a long time and has reached the server's offline message storage limit. In the **Conversations** app, you'll see a rose-red :fontawesome-solid-circle-exclamation:{ .rose } symbol below the messages. You will also notice a change in the color of the message encryption indicator from gray to a rose-red color :material-shield-check:{ .gray } :octicons-arrow-right-24: :material-shield-check:{ .rose }. You can get up-to-date information about offline message limits in the [Status](/en/status) section and more specifically in the [Account Options](/en/status#account-options).

In the event that you cannot send any messages, the reasons may be as follows:

- You are not connected to the Internet.

    !!! success "Solution"

         - Make sure you have access to the Internet;
         - Turn off and on the connection to the wireless network;
         - If possible, change the network through which you connect to the Internet;
         - If you are on a mobile device - try a mobile data connection.

- You have entered the list of blocked **IP** addresses.

    !!! success "Solution"

         - Wait for the address to be automatically removed (the time depends on the number of illegal attempts to access the service);
         - If possible, change the network through which you connect to the Internet;
         - If you are on a mobile device - try a connection via mobile data.

- The server is down.

    !!! success "Solution"

         Wait for the problem to be fixed. You can follow the availability of the service live on [status.chatrix.one](https://status.chatrix.one) and on the [Status](/en/status#availability) page.


## Why do I get an error message when trying to register?

Registration on **Chatrix.One** works only with an invite. To get one, open [chatrix.one/join](https://chatrix.one/join), pass the human check and follow the invite page. You can also register with an invite link or QR code that you received. To protect the service from bots and abuse, there are limits:

- At most one registration per hour through the invite page;
- In an app, registration works only with an invite, at most one per hour from the same **IP** address;
- After many attempts to illegally access the service, the **IP** address is blocked for six hours.

Also check that registration is open: [Account Registrations](/en/status#account-registrations) on the Status page must show ++"OPEN"++. In all other cases, try again later. All ways to register are described in [Registration](/en/account/registration#ways-to-register-an-account).


## Why can't I reply to the Bot?

After registration, the Bot sends you a question to check that you are a person (the **Bot or Not** test): reply with the word it gives you. Until you reply, your account is limited: no group chats on this server, no file sharing and lower speed. The Bot cannot read encrypted messages. If **OMEMO** is on in the chat with it, your answer arrives as unreadable text and the Bot cannot check it. Turn off encryption in this chat only and send your unencrypted answer again:

- **Chatrix.One** and **Conversations**: tap the lock :material-lock: at the top of the chat and choose **Clear text**;
- **Gajim**: click the lock next to the message field and turn encryption off.

The change applies only to the chat with the Bot. All your other chats stay encrypted.

!!! warning "Caution"

     If there is no reply within 24 hours, the account is suspended, and deleted 7 days after that. Suspended by mistake? [Contact an administrator](/en/about#contacts) within those 7 days and the account will be restored. See also [Terms](/en/terms#additional).


## Why do I get an invalid **SSL/TLS** certificate message?

You are probably using a device with an outdated operating system (**Android** 6 or 7). You can manually accept the certificate.

!!! warning "Caution"

     Before manually accepting a certificate, you **must** pay attention and make sure it is registered for the following domains: `chatrix.one`, `conference.chatrix.one`, `pubsub.chatrix.one`, `proxy.chatrix.one` and `upload.chatrix.one`. Otherwise, you may become a victim of the so-called [Man-In-The-Middle](https://en.wikipedia.org/wiki/Man-in-the-middle_attack) hacking attack.


## Why can't I have audio and video communication with **Gajim**?

**Gajim** removed audio and video calls in version 2.0, on all operating systems. For calls on a computer, use **Dino** on **Linux**. On phones, **Chatrix.One**, **Conversations** and **Monal** support calls.


## How do I turn off message archiving?

If you do not want the messages to be stored for the specified period, you have the option to turn off archiving.

- **Chatrix.One** and **Conversations**

`Manage accounts` → `Choose the account` → `⋮` → `Archiving preferences` → `Never`

- **Gajim**

`Avatar Picture` → `Settings` → `Archiving` → `Preferences` → `No Messages`

The account must be online. **Keep Chat History** under **Privacy** only sets how long Gajim keeps the history on your computer; it does not change the archive on the server.

For other clients, the procedure is similar.


## What data do you store on the server?

Detailed information can be found in the [Privacy](/en/privacy#view-stored-data) article.


## What data is transferred to enable **Push Notifications**?

**Chatrix.One** for Android does not use push notifications: the app keeps its own connection to the server, so nothing goes through Google.

**Conversations** from Google Play and **Monal** on iOS use push. While the app is asleep, the server sends a short "wake up" signal to the app's push service, which passes it on through Google or Apple. The signal contains **no** message text and **no** sender, only a placeholder ("New message"). The app then wakes up, connects to the server and fetches the messages itself. How this works for **Conversations** is described on the [p2 project page](https://codeberg.org/iNPUTmice/p2) (Codeberg).


## Are the photos I upload encrypted?

Yes, but only if you have enabled end-to-end encryption, for example **OMEMO**.


## What would a photo that is stored on the server in encrypted form look like?

It does not look like a picture at all. If it is downloaded from the server, it cannot be opened on a computer or any other device: without the key, which only the apps in the chat have, the file is just unreadable random data.


## Once you have access to the server, can you decrypt users' messages and files?

Administrator access alone is not sufficient to decrypt communication and files stored on the server. The keys with which the encryption was performed are also needed, and they are stored on the users' devices. Therefore, I am unable to access the communication in readable form.

!!! info "Information"

     One of the things that I am extremely responsible for is that personal communication remains truly personal. For more information, see the [Privacy](/en/privacy) section.


## Will the service be available after "**X**" years?

This service is not currently scheduled to be discontinued. Until I run into financial difficulties or other serious reasons arise, I will offer the **XMPP** service. Termination will of course be announced in due course.

!!! info "Information"

     If you want to ensure the long-term functioning of **Chatrix.One**, you can participate in the financing. If you need more information, please contact an administrator.


## What costs does this type of service generate?

- Purchase of a domain, as well as an annual fee;
- Monthly server rent - cloud or physical;
- Internet costs - generated traffic;
- Electricity costs;
- Second server - to store backup copies of critical information;
- Hardware - upgrades and replacement of defective parts;
- Personal time - daily.


## How can I become a sponsor?

It is enough to help pay one monthly bill, for any of the specified costs listed in [What costs does this type of service generate?](/en/faq#what-costs-does-this-type-of-service-generate).


## Can I help pay more than one monthly bill?

Yes. Any kind of help is always welcome.


## Are there perks for sponsors?

Of course! Sponsors get more room and a longer history. There is no fixed price: any help with the server's costs counts.

--8<-- "includes/plans-en.md"

> Labels marked *soon* are being prepared and are not active yet.


## Will my name be listed on this website if I am a sponsor?

Only if you insist on it.

## Can I donate anonymously?

To donate anonymously, you can transfer funds to our Monero wallet:

`49r9YTbTKNP1ekK8EffAhvVCxEGo9dZqDYtGccGLS1GZNYsK1Wy2AQxB7k1gGhRNuHTTsAf9A8gWYej9ConhkteA72fSmJD`

You can also find the number as a QR code at the bottom of this site.

If you would like the extra space for sponsors, send us an XMPP message from your account to admin@chatrix.one after the donation. This way we learn only your username, not who you are.

## Why do you even offer such a service?

Because I have the desire, opportunity and time, but above all it gives me great pleasure and last but not least - I like to control my own data whenever possible.


## Why is the service free?

Because at the moment I can afford it.


## How secure is the service?

The current **XMPP** standards allow very secure messaging - you just have to use them! I constantly monitor and implement the latest encryption methods. I also block connections over insecure channels. In order to reduce the scope for hackers, **SSH** access and web-based server administration are open only to trusted addresses. The firewall is set as restrictive as possible. Communication is secured by **TLS** certificate from [Let's Encrypt](https://letsencrypt.org/). Key exchange is via [Diffie-Hellman](https://en.wikipedia.org/wiki/Diffie-Hellman).


## How stable is the service?

My observations on **XMPP** based service since 2018 to date show that the service is extremely stable. At the moment, the server has enough [RAM](https://en.wikipedia.org/wiki/Random-access_memory), so that it can accommodate several thousand active users at the same time.


## Are you up to date with the latest developments in **XMPP**?

As soon as it is technically possible and reasonable, new **XMPP** extensions and best practices will be implemented on this server. For me, full compatibility with the flagship **Conversations** project, which has undoubtedly helped **XMPP** reach new heights in recent years, is important. The current result for **Chatrix.One** is on [XMPP Providers](https://providers.xmpp.net/provider/chatrix.one/). In **Chatrix.One** or **Conversations** you can check the server yourself: `Manage accounts` → the account → `⋮` → `Server info`.


## What database are you using?

I am using [PostgreSQL](https://www.postgresql.org/).


## Are passwords stored in readable form?

No. Passwords are encrypted using the [SCRAM-SHA-1](https://wiki.xmpp.org/web/SASL_Authentication_and_SCRAM#SCRAM-SHA-1(-PLUS)) mechanism.


## Why is it called **Chatrix.One**?

Because it's primarily a **Chat**. Originally intended to be used only among **R**elatives, it was hosted on an **I**ntel NUC and based on **X**MPP. The ending **One** - because it is the only method of this type of communication that I need at the moment. And last but not least, because the domain was free.

```mermaid
flowchart BT
     A[<b>Chat</b>] ---> |Chat| R(<b>Chatrix.One</b>)
     B[<b>R</b>elatives] ---> |r| R
     C[<b>I</b>ntel NUC] ---> |i| R
     D[<b>X</b>MPP] ---> |x| R
     E[<b>One</b>] ---> |One| R
```


## How many people deal with the administration?

At the moment I am the only person, which has its advantages and disadvantages.

!!! warning "Caution!"

     Main Drawback: [Bus Factor](https://en.wikipedia.org/wiki/Bus_factor) = 1


## If you decided to stop the project tomorrow, what would that mean for us - the users?

The good news is that the **XMPP** network is not owned by a single person or company. The network is distributed among thousands. All you have to do is create an account with another provider, transfer your contact list, and you can continue communicating with whoever you want.


## How much electricity does it use?

In order to minimize electricity consumption, the server runs on a processor based on the **ARM** architecture (Ampere Altra) in Oracle's data center. The processor itself uses more, but it is shared by hundreds of virtual machines, so the share of **Chatrix.One** is below 10 W. Most of the time the server is under 10% load.


## Why **Ejabberd** and not **Prosody**?

There are many reasons for my decision to choose **Ejabberd**. Most of them are based on the flaws I find in **Prosody**, and they probably won't be fixed anytime soon:

- **Prosody** consumes more system memory. The situation has improved a bit with `mod_external_upload` and the new versions of the **PostgreSQL** binding code, but there is still a lot to be desired;
- **Prosody** uses only one CPU core;
- Cannot be upgraded in a cluster;
- In the future, if there is a need, I would not be able to provide a service of the [**High Availability**](https://en.wikipedia.org/wiki/High_availability) type;
- Sometimes not keeping up with the new **XMPP** standards required by the **Conversations** app for **Android**;
- For voice and video connection requires installation of additional [STUN](https://en.wikipedia.org/wiki/STUN)/[TURN](https://en.wikipedia.org/wiki/Traversal_Using_Relays_around_NAT) server.

**Ejabberd** has some advantages over **Prosody**:

- Developers have many years of experience with **XMPP** - **Ejabberd** is a very mature platform;
- The [Erlang](https://en.wikipedia.org/wiki/Erlang_(programming_language)) language, in which **Ejabberd** is written, was created exactly for this kind of applications and is known for its high performance;
- **Ejabberd** uses all available CPU cores;
- Can be integrated into a cluster;
- It has been used for many years by large [corporations](https://www.rst.software/blog/22-companies-using-xmpp-and-ejabberd-to-build-instant-messaging-services), which confirms its stability;
- Supported by the company [ProcessOne](https://www.process-one.net/) which has a clear funding mechanism;
- **Conversations.im** uses **Ejabberd** and in development the vendor refers to it instead of **Prosody**.

Do not get me wrong. I still see in **Prosody** a wonderful opportunity to create an **XMPP** server. I even still maintain and use one. It is an indisputable fact that it is extremely easy to work with.


## Do you offer other free services?

At the moment, the following services are functioning on this domain:

- [x] **XMPP** - `chatrix.one`
- [x] **Web Chat** - `https://chatrix.one/webchat` 
- [x] **NTP Server** - `time.chatrix.one`
- [x] **Website** - `https://chatrix.one`
- [x] **Online Documentation** - `https://docs.chatrix.one`
- [x] **Blog** - `https://blog.chatrix.one`
- [ ] **DNS**
- [ ] **Email**
- [ ] **Matrix** server
- [ ] **Nextcloud**

!!! info "Information"

     Only **XMPP**, **NTP** and the websites are publicly available services. The rest are in the experimental phase. If any of them do become publicly accessible, this will be announced on the web page. You will also notice the change in color of the *circle with a checkmark* symbol, in front of the corresponding service from gray :material-checkbox-marked-circle:{ .gray } to green :material-checkbox-marked-circle:{ .green }. The URL address will be written next to the relevant service.

!!! tip "Tip"

     Please do not send emails or messages inquiring about dates and deadlines for public access to services other than **XMPP**. Inquiries of this nature **will not** be answered.

## Are you planning to have a free **Matrix** server with public access?

Currently [Matrix](https://en.wikipedia.org/wiki/Matrix_(protocol)) is functional but not publicly accessible. The maintenance of this platform is much more complex and time-consuming, and therefore costs more personal time. It also requires more hardware and financial resources. In any case, I will need at least one more volunteer, experienced in **Linux** system administration, willing to invest **for free** some of their free time and a lot of :octicons-heart-fill-24:{ .heart .red } in the name of the cause.


## Are you planning to have a free, publicly accessible email service?

Email is currently functional but not publicly accessible. The maintenance of this type of service is associated with a significantly greater responsibility to the end user. Of utmost importance is the round-the-clock monitoring of the system in order to prevent security-related incidents. It is complex to integrate, but maintenance is even more complex and time-consuming, and therefore costs much more personal time. It requires a large hardware and financial resource. In any case, I will need at least one or two more volunteers, experienced in **Linux** system administration, willing to invest **for free** some of their free time and a lot of :octicons-heart-fill-24:{ .heart .red } in the name of the cause.


## Are you planning to have a free publicly accessible file storage cloud?

Currently, cloud file storage is operational, but not publicly accessible. The maintenance of this type of service is related to the provision of an array to store a significant amount of data. Responsibility to the end user is a serious part of this business. Of utmost importance is the round-the-clock monitoring of the system in order to prevent security-related incidents. Maintenance is labor-intensive, and therefore costs much more personal time. It requires a serious investment in hardware. In any case, I will need at least one or two more volunteers, experienced in **Linux** system administration, willing to invest **for free** some of their free time and a lot of :octicons-heart-fill-24:{ .heart .red } in the name of the cause.


## Are there terms and conditions for using the service?

The rules for using the service can be found in the [Terms](/en/terms) section.


## Can I report a violation of the terms of service?

See the [Terms](/en/terms) section and specifically the [Reporting a violation](/en/terms#reporting-a-violation) section.


## Why was my account deleted?

Read the [Terms](/en/terms) section and more specifically the [Additional](/en/terms#additional) part.


## How to restore a deleted profile?

No such option exists. Once deleted, the profile cannot be recovered. Read the [Terms](/en/terms) section and more specifically the [Additional](/en/terms#additional).


## Will you know if the service becomes unavailable?

The service is monitored 24/7 across various indicators. I also use it daily, so if any issues arise, I will be notified within seconds. Therefore, you don’t need to contact me to report a problem; I will ensure that it is addressed promptly.

!!! info "Information"

     I take **continuity of service** extremely seriously, but keep in mind that I have a family and personal commitments. Therefore, sending a bunch of messages or emails asking questions like: *When are you going to fix the problem?* won't do me any good.


## Is the service available outside Bulgaria?

You can use **Chatrix.One** from anywhere in the world. There are currently no [GeoIP](https://en.wikipedia.org/wiki/Geo-blocking) traffic blocking rules applied.


## Where can I track incidents?

The live status, incidents and service interruptions are on [status.chatrix.one](https://status.chatrix.one). Planned maintenance and past incidents are also listed on the [Status](/en/status) page.

## What technology stack powers Chatrix.One?

Chatrix.One is built entirely on open source software.

| Technology | Role |
|:-----------|:-----|
| [XMPP](https://xmpp.org/) | Open messaging protocol — the foundation of the service |
| [Ejabberd](https://github.com/processone/ejabberd) | XMPP server platform |
| [Ubuntu](https://ubuntu.com/) / [Debian](https://www.debian.org/) | Operating systems: Ubuntu on the XMPP server, Debian on the backup server |
| [PostgreSQL](https://www.postgresql.org/) | Database |
| [Converse.js](https://conversejs.org/) | Web chat |
| [NGINX](https://nginx.org/) | Web server and reverse proxy |
| [OpenSSL](https://www.openssl.org/) | TLS encryption library |
| [Ansible](https://www.ansible.com/) | Infrastructure automation |
| [Docker](https://www.docker.com/) | Container runtime (status page) |
| [Git](https://git-scm.com/) | Version control |



## Is technical information available for the service?

Check in the [Status](/en/status) and more specifically in the [Technical data](/en/status#technical-data) section.


## Why is the category **B** in **XMPP Providers**, and not **A** as before?

Because registration in an app works only with an invite. **XMPP Providers** gives category **A** only to servers where anyone can register in an app at any time. The invite protects the service from bot registrations. All other functions remain unchanged.


## How can I contact you?

Contacts are available at the bottom of the page, as well as in the [About](/en/about#contacts) tab. If you are using a mobile device please check the :material-menu: menu.


## Why don't you answer my question?

I've probably already answered your question in the lines above.

[^fluux]: New, from ProcessOne, the makers of Ejabberd, the software behind **Chatrix.One**. **Fluux Messenger** encrypts with **OpenPGP** (OX). It has no **OMEMO** yet, so it cannot read messages encrypted with **OMEMO**.
