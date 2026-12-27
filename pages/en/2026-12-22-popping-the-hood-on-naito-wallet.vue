<template>
  <article-shell
    :date="article.date"
    :tags="article.tags"
    :img="article.img"
    :title="article.title"
    :summary="article.summary"
    :link="article.link"
    :hyvorId="article.hyvorId"
  >
    <aside>
      naito Wallet is out! Get it at
      <a href="https://naito.one/wallet">naito.one/wallet</a>
    </aside>
    <p>Oh hi there, didn't expect me back so soon, did you?</p>
    <p>(You probably did, I told you I would do another post on launch)</p>
    <p>
      naito Wallet launched today! Thank you to everyone who participated in the
      Beta, I got a few extra bugs fixed and some small features added.
    </p>
    <p>
      I was also hard at work releasing the apps. You can get the Android app
      right now on the
      <a
        href="https://play.google.com/store/apps/details?id=one.naito.wallet.play"
        >Play Store</a
      >! <strong>Please download it and leave a review</strong>, it would really
      help get things started. Thank you! The iPhone app is still waiting on
      Apple, and should follow in a few days.
    </p>
    <p>
      If like me you hate Google, I also got you covered. An APK is built
      automatically from the public source code and available on
      <a href="https://github.com/naito-one/one.naito.wallet/releases">GitHub</a
      >. It checks our own server to see if it's running the latest version, and
      proposes to download the new one. No leak to Google or GitHub.
    </p>
    <p>
      In this article, I wanted to go over the technical side of naito Wallet
      and how it ended up what it is: an end-to-end encrypted, post-quantum
      safe, local-first, real-time synchronized app with zero-trust,
      post-compromise security, no forward secrecy, and a threat model that
      allows the attacker to have full control of the server. Exciting stuff.
    </p>
    <p>
      The development happened in three seperate proof of concepts that later
      merged:
    </p>
    <ul>
      <li>The encryption layer</li>
      <li>The local-first real-time sync engine</li>
      <li>The “business logic”</li>
    </ul>
    <p>
      Like I said <a href="/en/2026-12-16-why-i-made-naito-wallet/">before</a>,
      it started with the business logic, two years ago, but that's the least
      interesting part, so I will skip it today.
    </p>

    <h3>The encryption layer</h3>
    <p>
      First they came for the data. For a while now I had this idea of building
      an end-to-end encryption stack that was “better than what's out there”.
      It's not hard to be better than most software, which has no encryption at
      all (no, encryption at rest is not something to be proud of *insert the
      name of every bank and service provider*, it's the bare minimum…).
    </p>
    <p>
      But it is a challenge to be as good as, and go further than, the providers
      that give you end-to-end encrypted services. My main references have
      always been Proton and Signal. I also discovered Filen, a German
      end-to-end encrypted drive, and CryptPad, an absolutely excellent
      self-hostable collaborative editing suite. All of them have public
      security whitepapers.
    </p>
    <p>
      At the time I was working on a completely different app, which I thought
      would be a good test bed for finally developing my encryption. That
      project did not get finished, and I left it with a slightly more advanced
      version of my encryption, but still at the stage of scattered notes. It
      felt like I could never put it all together, as it was a monumental task.
      This is the first thing I ever used AI for: rewriting my notes together
      coherently, and helping me identify where I still needed to research and
      take decisions. With that base, I started implementing a proof of concept.
      I knew that no matter which project I would use this in, that project
      would likely be a web app, so I implemented it in TypeScript.
    </p>

    <h4>Post-quantum, but hybrid</h4>
    <p>
      I used the <a href="https://paulmillr.com/noble/">noble</a> cryptography
      libraries, as they had a clean interface and were independently audited.
      In one night I caught up on quantum computing and its cryptographic
      implications. Noble's only non-audited library was the post-quantum one,
      which made me a bit sad. So I then looked into hybrid encryption, where
      you combine a regular elliptic curve cryptographic function with a
      post-quantum KEM (a key encapsulation mechanism, the post-quantum way of
      sending someone a secret only they can open). An attacker has to break
      both halves, so if one turns out to be weak, the other one still holds.
      And that was it: I found my holy grail.
    </p>
    <p>
      Noble even came with ready-made hybrid pairs, following
      <a
        href="https://cfrg.github.io/draft-irtf-cfrg-concrete-hybrid-kems/draft-irtf-cfrg-concrete-hybrid-kems.html"
        >the standards being drafted</a
      >. Weirdly, they pair the strongest post-quantum algorithm with a weaker
      elliptic curve. A hybrid is only as strong as its weakest half, so what's
      the point of a top-level post-quantum half? I ended up assembling my own
      pairs instead, with a curve as strong as its post-quantum partner, both
      for encryption and for signatures.
    </p>
    <p>
      So that's a first big difference from most of my references: hybrid
      post-quantum cryptography (<a
        href="https://signal.org/docs/specifications/pqxdh/"
        >Signal does it</a
      >
      for your chats). The downside? Bigger keys, slower roundtrips. Yay,
      numbers! A hybrid signature weighs 4,759 bytes, and a KEM ciphertext 1,635
      bytes. Handing a single 32-byte key to someone, signed, takes about 6.5 KB
      of post-quantum ceremony, 33x more than pre-quantum.
    </p>
    <p>
      This, by design, led me to another form of hybrid encryption (confusing, I
      know), between symmetric and asymmetric encryption. It's not feasible to
      use post-quantum cryptography to encrypt each individual piece of data.
      Quantum computers evidently
      <a href="https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf"
        >won't break symmetric encryption</a
      >
      such as
      <a href="https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-xchacha-03"
        >XChaCha20-Poly1305</a
      >, so it stays the logical approach for encrypting each piece of data. The
      hybrid KEM is only for producing shared secrets, from which you can derive
      symmetric encryption keys.
    </p>

    <h4>Your keys are your password</h4>
    <p>
      But how do you generate the KEM keys? This is another big departure from
      other designs, which has a real and opinionated impact on the final
      software's usability: I decided to derive the keys from the password. Most
      other services
      <a href="https://proton.me/support/how-is-the-private-key-stored"
        >generate keys and store them on their servers</a
      >, encrypted symmetrically with a key derived from your password. So far
      you might think that's not too different, and frankly my whole point is
      that it isn't.
    </p>
    <p>
      These services then go on to offer a recovery code, recovery phrase, etc.
      If you ever forget your password, that recovery code is still able to
      decrypt the keys that the server stored for you. Yay? Well, now you just
      have two passwords that you cannot lose instead of one. If you lose the
      recovery code, the keys are lost forever, and so is your data. The only
      truly safe place to store such a recovery code is a password manager, as
      writing it on paper or putting it on your unencrypted disk just means
      handing out your keys to any attacker. So if, to achieve the desired level
      of security, I am asking users to store a code in a password manager,
      well, my point is that I might as well force the user to store the
      password in a password manager in the first place. I see a few clear
      advantages:
    </p>
    <ul>
      <li>
        It forces good password practices, as the manager will propose a strong
        and unique password.
      </li>
      <li>
        A single secret has to be stored. And you can't forget where you put it
        since you need it for every login.
      </li>
      <li>
        It does not confuse the user or make quetionnable promises about
        recovery: your password is what gives access to your data, and nothing
        else.
      </li>
      <li>
        The keys can be computed anywhere as long as you have the password. You
        are not relying on the server to send you the keys.
      </li>
      <li>
        It is one less thing to store on the server that could potentially be
        brute forced, as the keys can be recomputed by the client and therefore
        don't need to be stored, even if you want to use the app from multiple
        devices. It all travels with your password.
      </li>
    </ul>
    <p>
      In exchange for this design, naito Wallet does not offer a “I forgot my
      password” button that lets you reset it. There is nothing to reset. And I
      argue this is less theatre, because an end-to-end encrypted service that
      claims it can recover your data is either in possession of your keys, or
      has just created another password that you cannot forget, and therefore
      another attack vector to steal your data and a fake sense of ease
      regarding data loss.
    </p>
    <p>
      Conflicting opinions are what drives innovation, so feel free to tell me
      you think this is not a good tradeof. I personally stand fully by it.
    </p>

    <h4>Logging in without telling the server your password</h4>
    <p>
      So now the flow is clear: you choose a strong password, and the app
      generates a keypair from it. But on regular services, you then send this
      password to the server, which stores it hashed so it can know it's you
      when you log in. If the app did that, whoever controls the server would
      now receive your password, and could therefore compute your keys.
    </p>
    <p>
      So I added another layer, similar to
      <a href="https://blueprints.cryptpad.org/document/whitepaper/"
        >what CryptPad does</a
      >: from your password, the app
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_51-key-derivation"
        >derives a secret</a
      >
      and splits it in half. The first half is your master key, used to generate
      the keypair. The second half is the authentication key, which the app
      sends to the server. It is mathematically impossible to get the password
      back from this second half, yet only someone who knows the full password
      can generate it. The server can now authenticate you without learning your
      password: your keys are safe!
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/key-derivation.png"
      alt="Your password goes through a slow derivation on your device, which makes a master key that never leaves the device and an auth key that the server stores hashed"
      description="From your password to your keys, your data will be free"
    ></clickable-image>
    <p>
      I still store that authentication key hashed, as is standard practice,
      although in my threat model that does not protect from anything, since I
      assume the attacker can read the traffic and therefore knows the
      authentication key.
    </p>

    <h4>Assume the server is evil</h4>
    <p>
      This already gave me things to think about for the sync engine and
      business layer: the server was not gonna be able to be trusted with saving
      and delivering data. The integrity will have to be handled by the client.
      This restriction marries itself perfectly with the local-first approach,
      which has to work fully offline anyway. The server therefore becomes a
      centralized data storage system, and it only enforces non-cryptographic
      rules, which I have to accept an attacker can break.
    </p>
    <p>
      This is where the
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_2-threat-model"
        >covert attacker threat model</a
      >
      comes from: I assume the attacker has full server access, but will avoid
      breaking the service, as that would prevent them from harvesting any data,
      since the users would realize they are being attacked. Instead, the
      attacker will modify the code of the server to try and trick the users
      into handing them encryption keys, which can be done in a few ways I will
      come back to later.
    </p>
    <p>
      That's also what makes your data mostly tamper-proof. To do its job, the
      server has to read
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_62-plaintext-metadata"
        >a few things about each row</a
      >: which row it is, which account or wallet it belongs to, when it was
      last changed, and whether it's deleted. But these are sealed together with
      the encrypted content. If the server moves a record to another account,
      backdates a change or marks something as deleted, the row simply fails to
      decrypt on your device. So it can't do it without breaking things and
      getting noticed, which is exactly what my covert attacker can't afford.
    </p>

    <h4>No 2FA, no decoys</h4>
    <p>
      The same threat model is why there is no two-factor authentication. 2FA
      protects the login, but my main attacker doesn't need to log in: they
      control the server, already hold all the encrypted data, and with your
      password, can decrypt it directly. Against attackers without server
      access, the protection is very minimal: without the password nothing can
      be read anyway, even if they managed to impersonate you as far as the
      backend is concerned. Without your password they also cannot impersonate
      you to other users (more in a bit).
    </p>
    <p>
      For the same reason, I gave up on constant timing. At first, the server
      answered exactly the same, and just as fast, whether an account existed or
      not. But once you start, every endpoint needs to return believable, stable
      fake data for accounts that don't exist (salts, public keys, etc. etc.).
      It added a lot of complexity to the backend, made all requests slower, and
      protected against the same very little as 2FA. As I wrote in my notes at
      the time, it “sounds fun, but again, doesn't serve our threat model”. Just
      not worth it for naito Wallet.
    </p>

    <h4>Knowing who's who</h4>
    <p>
      On top of encryption, I also needed a way for users to know who made a
      certain piece of data. This is covered by signatures. A KEM keypair cannot
      sign anything, so the app actually generates a second keypair just for
      signing, which also uses a hybrid post-quantum approach.
    </p>
    <p>
      Since I knew at this point that the app I was targeting would share data
      between users, this means sharing the public keys: the encryption public
      key can simply be signed with the signing private key, so that's easy. If
      the server tries to serve a different key, the signature is wrong. The
      tricky part is: how do you share the signing public key in a way that the
      server cannot replace it, even though it is the one that distributes it?
    </p>
    <p>
      Here I took inspiration from Signal's
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_72-greeting-links-and-fingerprint-verification"
        >out-of-band verification</a
      >. The greeting link or QR code in naito Wallet is a way for you to share
      the fingerprint of your public signing key through a secure channel: in
      person via the QR code, or through a chat app you trust via the link. The
      recipient looks up the key on the server, and validates the fingerprint
      themselves, which prevents the server from sending a wrong one. From
      there, the recipient can validate all of your data and keys. The procedure
      has to be done the other way around too, so you know which keys are
      theirs.
    </p>
    <p>
      My proof of concept actually started with visual fingerprints:
      Signal-style safety numbers, and even a hand-made list of 1,024 emoji
      (Telegram call style). I switched away from them, and
      <a href="https://signal.org/blog/safety-number-updates/">Signal did too</a
      >. We both realized independently that it isn't necessary: the link and
      the QR code already carry the proof, so there is no need to manually read
      something. A short code you can read out also has fewer bits of security,
      so it would be easier to attack. The link and QR code approach is very
      strong in comparison, and more seamless.
    </p>
    <p>
      Each user can then record this as a known user. The list of known users is
      encrypted with a key only its owner has (also derived from their
      password), so even though the server stores and distributes it, it can
      neither read nor modify it.
    </p>
    <p>
      Every time a user changes their password, their keys change, and so this
      verification has to be done again.
    </p>
    <p>
      This is where one big
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_10-residual-risks"
        >remaining friction point</a
      >
      of the design lives: the server cannot forge a known user, but it can
      serve an older, real known user that you saved in the past. There is no
      way to “unverify” a key you once verified. If the attacker learns the
      password of someone, and that person realizes their password leaked and
      changes it, the attacker could simply not serve that new key, and keep
      serving the old one. To reduce this risk, I added a version number and the
      verification date to all known users, to try and make it obvious if an
      entry ever gets reversed. Trusted devices also keep the latest entries
      they've seen, and are very unlikely to be tricked by the server.
    </p>

    <h4>Sharing a wallet</h4>
    <p>
      So this covers keys, and knowing which key is whose. To encrypt data to be
      shared by multiple people, a key is generated for a domain, similar to
      <a href="https://cdn.filen.io/whitepaper.pdf">Filen's sharing</a>. In
      naito Wallet, the encryption domain is the wallet, and it becomes the unit
      of sharing: everything in that wallet is encrypted with this key,
      therefore it is all shared at once. Anyone with the key can read it and
      write valid rows for it.
    </p>
    <p>
      I could have implemented a more complex system like CryptPad, where each
      person signs their changes and each client can decide if that person was
      supposed to be allowed to make changes. But for naito Wallet, since you
      only share with trusted people, I decided to make the
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_82-read-and-write-access"
        >read/write enforcement server-side</a
      >. This only means that someone you know and are sharing a wallet with
      could, if they compromised the server, change your wallet that you already
      allowed them to read. This sounds more like a prank than a serious attack
      scenario. In exchange for this simplification, I was able to keep the
      wallet encryption efficient, meaning fast on all devices. Signing each
      record could have quickly become impossible, especially with post-quantum
      signatures (remember, 4,759 bytes each). So this simplification is an
      acceptable compromise for the application logic, and to allow post-quantum
      cryptography.
    </p>

    <h4>Kicking someone out</h4>
    <p>
      Since you share the encryption key, to achieve post-compromise security,
      revoking someone's access or changing your password means
      <a
        href="https://naito.one/wallet/docs/security-and-privacy/security-whitepaper#_83-revocation-and-key-rotation"
        >rotating the key</a
      >. Rotating the key of a big wallet means re-encrypting every row. This
      was heavily tested later with the actual business logic, so that it
      doesn't take too long: about 2 seconds for 10,000 records, and 11 seconds
      for 50,000, on a laptop. But the fact remains, and it pushed even further
      towards the simple symmetric row encryption with no signature.
    </p>
    <p>
      Quick vocabulary check before the next bit. Forward secrecy means a key
      stolen today can't open what was written before. Post-compromise security
      means a key stolen today stops working on what's written after you fix the
      leak.
    </p>
    <p>
      There is no forward secrecy in the design, because the server holds the
      entire history of data and must be able to give it to one of your new
      devices, which, only from your password, must be able to decrypt it. In
      that sense, an attacker that made a copy of the encrypted database at any
      point, and later learns your password, will always be able to read that
      copy of the database. Only post-compromise security is ensured, and only
      if you learn of your password exposure and change it. Everything written
      afterwards is under new keys.
    </p>
    <p>
      I rejected Filen's key chaining approach. Their idea is to avoid
      re-encrypting everything, which is understandable when you could have
      terabytes of data. New data is encrypted under the new key, and everything
      else stays under the previous key, which can, in chain, be derived back
      from the new key. This provides only partial post-compromise security:
      only the data written after is safe. With their approach, an attacker that
      only gets a copy of the database way after you changed your password can
      still decrypt most of your data. In naito Wallet's case, if the attacker
      did not have a database copy before you changed your password, if they get
      one later, they cannot read anything. In Filen, I argue this creates a
      false sense of security when you change your keys, since the old keys
      still decrypts all the untouched data.
    </p>
    <p>
      This is however not relevant for naito Wallet, as in my threat model, the
      attacker has server access and therefore always has a backup of the
      encrypted database available. Which is why, even though my design is
      better than Filen's, I can still only claim post-compromise security, and
      not forward secrecy like Signal can, for example.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/old-password.png"
      alt="Timelines of which data someone holding your old password can read, for naito Wallet, Filen's key chaining, and Signal"
      description="What someone holding your old password can read, under my threat model and a more common one"
    ></clickable-image>
    <p>
      Signal only stores the full history on your phone, and sends it
      (encrypted) between your devices. During conversations, the keys get
      ratcheted often, and therefore anyone catching a key only reads the few
      messages around that moment, nothing before, nothing after. That is true
      forward secrecy and post-compromise security, which I did not implement,
      as it would prevent a feature that I wanted: to have the app work on any
      device, without having to have another device online to share the history.
      In that sense, the server also acts as a backup, which is a nice feature
      to get in exchange.
    </p>

    <h4>The hole every web app has</h4>
    <p>
      There is one attack that none of this can stop, and it's the biggest
      remaining risk for naito Wallet, as for any end-to-end encrypted web app:
      in the browser, our server sends you the app's code every time you open
      it. A compromised server could send you a modified version that grabs your
      password as you type it. No protection inside the app can prevent that,
      since the modified version would replace that protection too.
    </p>
    <p>
      The mobile apps already close this hole: your phone checks the signature
      of every update. For the browser, we plan to support
      <a href="https://webcat.tech">WEBCAT</a>, a project of the Freedom of the
      Press Foundation. With its Firefox extension installed, your browser
      checks every file of the app against a list we sign and publish in a
      public log, and blocks the app if a file doesn't match. A modified version
      would then have to be published where everyone can see it, which, again,
      is exactly what my covert attacker can't afford.
    </p>

    <h3>The sync engine</h3>
    <p>
      This second part won't be as long. With this nice encryption prototype,
      that already outlined some requirements for how the app needed to work, I
      started on a separate proof of concept of just the sync. I quickly tested
      some ready-made things, such as
      <a href="https://www.powersync.com">PowerSync</a>, but nothing had the
      flexibility of fitting my custom encryption layer in the middle, and the
      encryption layer is the most important part of all this.
    </p>
    <p>
      I also had to think about how to sync the interface with the data source.
      In my business logic proof of concept, I had used
      <a href="https://pouchdb.com">PouchDB</a>, a client-side implementation of
      <a href="https://couchdb.apache.org">CouchDB</a>, which is a NoSQL
      database that fits in the browser's IndexedDB. It allowed live queries
      that updated the UI, so switching pages and filters would instantly load
      the data from the database. It was however slow at inserting new things,
      had poor integrity (it's NoSQL after all, to each their strength), and I
      gave up when I had to find a way to sync it with authentication two years
      ago. This time I had a quick look at it, and realized that there too, it
      would be a pain to implement encryption in the middle, plus I was not
      satisfied with the slow writes.
    </p>
    <p>
      Another requirement was for the backend to be able to push changes from
      other devices live. This means a backend layer that gets signals from a
      database, and a frontend layer that gets signals from a database.
      Moreover, the schema was going to be very similar on both sides, since
      they store essentially the same thing. And finally, I needed to implement
      some kind of conflict resolution system, which again needed to work
      exactly the same way in the frontend database as in the backend database.
      My obvious backend choice was PostgreSQL, because it's just state of the
      art, and has built-in notifications for when things change, as well as
      functions that could handle the conflict resolution, which I wanted to
      implement with a simple last-write-wins.
    </p>
    <p>
      This is when I discovered <a href="https://pglite.dev">PGlite</a>, which
      is PostgreSQL compiled to WASM, that runs on the client. Amazing! It also
      fixed one of the old prototype's bugs for free: the prototype used to
      store each account's balance at intermediary times to efficiently show
      totals and charts, and the balance would sometimes drift. Now a balance is
      a plain sum query: it can never drift, is always up to date, and is super
      fast to compute.
    </p>
    <p>
      So that's the final stack for the sync engine: a PostgreSQL backend
      database, a backend (Encore in this case, I'll get to this shortly), a
      frontend (Nuxt) and a PostgreSQL frontend database. The databases share
      triggers for conflict resolution, so it's guaranteed to be consistent
      offline and online.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/sync-stack.png"
      alt="The app pages read from PGlite on your device, the sync engine sends encrypted rows over a WebSocket to Encore, which stores them in PostgreSQL and pushes them to your other devices"
      description="The sync stack: Postgres on both ends, with the same triggers"
    ></clickable-image>
    <p>
      The last-write-wins is implemented with a column that stores when a change
      was made, and rows are soft deleted with a deletion flag. Deletion is just
      another regular change. Every row has a UUID. When the client or the
      server receives a row, if another row with the same UUID exists, it simply
      keeps the one that was written last. This handles very cleanly working on
      multiple devices, some online and some offline. Online, the other device
      already has your change, so nothing is lost. The only thing you could lose
      is if you change one part of a record offline, say the date, then before
      that device goes online, you edit the amount from another device. When the
      conflict resolves, the amount change wins, and the date goes back to the
      old value. The last-write-wins is per row, not per column. To make it per
      column means only the frontend can ensure the integrity, since the columns
      are encrypted and the backend never sees them. Here, frontend and backend
      agree in a well orchestrated manner. Considering naito Wallet's use case
      (users mostly online, shared wallets mostly for reading, existing records
      rarely changed), this method of conflict resolution is absolutely perfect:
      blazing fast, resistant to errors and repetition.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/last-write-wins.png"
      alt="A phone edits a record's date offline at 10:00, a laptop edits its amount at 10:05, and when the phone comes back online, the laptop's newer version wins on both devices"
      description="Last write wins, per row: the amount edit stays, the date edit is lost"
    ></clickable-image>
    <p>
      The sync engine itself went through a few iterations. I first tried to be
      smart, and made each page only listen for the data changes it actually
      needed. That turned out to make the sync engine a lot more complex, and
      less efficient in the end. So the final design is very simple: one
      connection per wallet. There is no setting to choose what is available
      offline (like in previous iterations), everything always is, and it's
      still efficient.
    </p>
    <p>
      Echo suppression was another big challenge: when your device uploads a
      change, the server announces it to every device listening, including
      yours, which just sent it. Last-write-wins already made that harmless for
      the integrity of the data, but it doubled the traffic of every upload. A
      key rotation would send the whole wallet up, and receive all of it back.
      So getting rid of the echo was all about optimizing and reducing the
      traffic.
    </p>
    <p>
      Now a quick note on the stacks between the databases. The backend is
      <a href="https://encore.dev">Encore</a>. I settled on it because it
      allowed building to a Docker image and self-deploying, although their main
      thing is deploying to their cloud, which I never used. It's very simple
      and stays out of the way, not much to say. Oh right, it has a Go and a
      TypeScript version. Guess which one I chose. Since some code is shared
      between the frontend and backend, it made perfect sense to have the entire
      codebase in TypeScript. The frontend uses
      <a href="https://nuxt.com">Nuxt</a>, which is my go-to over Vue, even for
      a single-page app, since it's easy to extend, has middlewares, and allows
      server-rendering only part of the app, which in this case made sense to
      make the index, sign-up and login pages load even faster.
    </p>
    <p>
      In the frontend, all tabs share one database. It runs in a worker of one
      tab, elected as the leader, and the other tabs send it their queries. When
      that tab closes, another one takes over. That's what allows multiple tabs
      to work seamlessly. A service worker caches the entire app offline, which
      is what makes it truly local-first: once you loaded it, you can keep
      loading it even without internet.
    </p>
    <p>
      And for the mobile apps, well, I was not going to reinvent the wheel. They
      are beautifully integrated webviews of the same codebase, with the same
      PostgreSQL database. Lots of testing and optimizing was done to work well
      on mobile and on slow devices. For example, I had to write my own live
      query system, which took the app from unusable on slow devices to
      lightning fast, on par with desktops. I also made saving the database to
      the device a lot cheaper. The app carries a slightly higher load time than
      a native mobile app or a web app using IndexedDB directly, which I
      accepted as well worth it for the full power of Postgres across the
      ecosystem. One limitation is that on old phones with 32-bit webviews and
      not much free RAM, the mobile apps could be unable to load. But it's the
      same in Chrome on that device. Weirdly but thankfully, Firefox Mobile
      works like a charm with the web app on the same devices.
    </p>

    <h3>Conclusion</h3>
    <p>
      I think that covers what I wanted to write about. Hopefully this was
      interesting to read, and it gave you some insights into how naito Wallet
      works, the amount of work that went into it, and gave you ideas of what is
      possible and what you should expect from the apps you use in terms of
      security. I did not invent anything new here: as is usual with me, I deep
      dived, found the best of what humanity has achieved, and assembled it into
      something smart and efficient, without putting profit first.
    </p>
    <p>
      To put some numbers on that amount of work: the app itself is 442 commits
      and about 1,600 tests, in 15 weeks. And that's not the whole picture, as
      it doesn't count the 2024 prototype, the sync proof of concept, or all the
      time spent thinking about the encryption scheme, which is a lot harder to
      count. And then there is the scary amount of administrative work needed to
      release and sell such an app worldwide. Help.
    </p>
    <p>
      The
      <a href="https://github.com/naito-one/one.naito.wallet">sources</a> are
      publicly accessible (under the
      <a href="https://fsl.software">Functional Source License</a>, and each
      release becomes Apache 2.0 two years later), and everything in this
      article is explained in detail in
      <a href="https://naito.one/wallet/docs/security-and-privacy"
        >the documentation</a
      >, if you want to dive in further. Don't hesitate to post questions or
      feedback below, I will make sure to answer everything I can. And if you
      find a security vulnerability in my design, I would appreciate it if you
      reported it on the <a href="https://naito.one/support">support page</a>. I
      plan on creating a bug bounty programme if the app works well and I have
      some money aside, and to finance an external security audit of the whole
      app.
    </p>
    <p>
      naito Wallet is available right now,
      <a href="https://wallet.naito.one">go test it</a> and consider subscribing
      to support my work. You can rest assured I will build more wonderful
      software and machines after I'm done with the rush of naito Wallet's
      release.
    </p>
    <p><br /></p>
    <p>Bidouille</p>
  </article-shell>
</template>
<script>
import ArticleShell from '../../components/articleshell'
import ClickableImage from '../../components/clickable-image'
import articles from '../../assets/articles'

export default {
  components: { ArticleShell, ClickableImage },
  data() {
    return {
      article: articles.en['2026-12-22-popping-the-hood-on-naito-wallet'],
    }
  },
}
</script>
