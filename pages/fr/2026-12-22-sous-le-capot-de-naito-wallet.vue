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
      naito Wallet est sorti&nbsp;! Disponible sur
      <a href="https://naito.one/fr/wallet">naito.one/wallet</a>
    </aside>
    <p>
      Hello&nbsp;! Vous ne vous attendiez pas à me revoir si vite, hein&nbsp;?
    </p>
    <p>
      (Bon, sûrement que si, j'avais dit que je ferais un autre article pour le
      lancement)
    </p>
    <p>
      naito Wallet est sorti aujourd'hui&nbsp;! Merci à toutes les personnes qui
      ont participé à la Beta, j'ai pu corriger quelques bugs de plus et ajouter
      quelques petites fonctionnalités.
    </p>
    <p>
      J'ai aussi bossé dur sur la sortie des apps. Vous pouvez dès maintenant
      télécharger l'app Android sur le
      <a
        href="https://play.google.com/store/apps/details?id=one.naito.wallet.play"
        >Play Store</a
      >&nbsp;!
      <strong>Téléchargez-la et laissez un avis s'il vous plaît</strong>, ça
      aiderait vraiment à lancer la machine. Merci&nbsp;! L'app iPhone attend
      encore le feu vert d'Apple, et devrait suivre dans quelques jours.
    </p>
    <p>
      Si comme moi vous détestez Google, j'ai aussi ce qu'il vous faut. Une APK
      est générée automatiquement depuis le code source public et disponible sur
      <a href="https://github.com/naito-one/one.naito.wallet/releases">GitHub</a
      >. Elle vérifie auprès de notre propre serveur si elle tourne sur la
      dernière version, et propose de télécharger la nouvelle. Aucune fuite vers
      Google ou GitHub.
    </p>
    <p>
      Dans cet article, je voulais parler du côté technique de naito Wallet et
      de comment l'app est devenue ce qu'elle est&nbsp;: une app chiffrée de
      bout en bout, résistante aux ordinateurs quantiques, local-first,
      synchronisée en temps réel, zero-trust, avec sécurité post-compromission,
      sans confidentialité persistante, et avec un modèle de menace qui laisse à
      l'attaquant le contrôle total du serveur. Que du bonheur.
    </p>
    <p>
      Le développement s'est fait en trois proofs of concept séparés, qui ont
      fusionné par la suite&nbsp;:
    </p>
    <ul>
      <li>La couche de chiffrement</li>
      <li>Le moteur de synchronisation local-first en temps réel</li>
      <li>La «&nbsp;logique métier&nbsp;»</li>
    </ul>
    <p>
      Comme je le disais
      <a href="/fr/2026-12-16-pourquoi-j-ai-cree-naito-wallet/"
        >la dernière fois</a
      >, tout a commencé avec la logique métier, il y a deux ans, mais c'est la
      partie la moins intéressante, donc je la saute aujourd'hui.
    </p>

    <h3>La couche de chiffrement</h3>
    <p>
      D'abord, ils sont venus chercher les données. Ça faisait un moment que
      j'avais en tête de construire un système de chiffrement de bout en bout
      «&nbsp;meilleur que ce qui existe&nbsp;». Ce n'est pas dur de faire mieux
      que la plupart des logiciels, qui n'ont pas de chiffrement du tout (non,
      le chiffrement au repos n'est pas un truc dont on peut être fier *insérez
      le nom de chaque banque et de chaque prestataire*, c'est le strict
      minimum…).
    </p>
    <p>
      Par contre, c'est un défi d'être aussi bon, et d'aller plus loin, que les
      services qui vous proposent du chiffrement de bout en bout. Mes références
      principales ont toujours été Proton et Signal. J'ai aussi découvert Filen,
      un drive allemand chiffré de bout en bout, et CryptPad, une suite
      d'édition collaborative auto-hébergeable absolument excellente. Toutes
      publient leur livre blanc de sécurité.
    </p>
    <p>
      À l'époque, je bossais sur une app complètement différente, qui me
      semblait être un bon terrain d'essai pour enfin développer mon
      chiffrement. Ce projet n'a jamais été terminé, et je suis reparti avec une
      version un peu plus avancée de mon chiffrement, mais toujours au stade de
      notes éparpillées. J'avais l'impression de ne jamais pouvoir tout
      assembler, tellement la tâche était monumentale. C'est la première chose
      pour laquelle j'ai utilisé de l'IA&nbsp;: réécrire mes notes de manière
      cohérente, et m'aider à identifier où je devais encore faire des
      recherches et prendre des décisions. Avec cette base, j'ai commencé à
      implémenter un proof of concept. Je savais que peu importe le projet dans
      lequel j'allais l'utiliser, ce serait sûrement une app web, donc je l'ai
      implémenté en TypeScript.
    </p>

    <h4>Post-quantique, mais hybride</h4>
    <p>
      J'ai utilisé les librairies de cryptographie
      <a href="https://paulmillr.com/noble/">noble</a>, parce qu'elles avaient
      une interface propre et étaient auditées de manière indépendante. En une
      nuit, je me suis mis à jour sur l'informatique quantique et ses
      conséquences pour la cryptographie. La seule librairie de noble pas
      auditée était justement la post-quantique, ce qui m'a un peu attristé. Je
      me suis donc penché sur le chiffrement hybride, où on combine une fonction
      cryptographique classique à courbe elliptique avec un KEM post-quantique
      (un mécanisme d'encapsulation de clé, la manière post-quantique d'envoyer
      à quelqu'un un secret que cette personne seule peut ouvrir). Un attaquant
      doit casser les deux moitiés, donc si l'une se révèle faible, l'autre
      tient toujours. Et voilà&nbsp;: j'avais trouvé mon Saint Graal.
    </p>
    <p>
      Noble proposait même des paires hybrides toutes prêtes, qui suivent
      <a
        href="https://cfrg.github.io/draft-irtf-cfrg-concrete-hybrid-kems/draft-irtf-cfrg-concrete-hybrid-kems.html"
        >les standards en cours de rédaction</a
      >. Bizarrement, elles associent l'algorithme post-quantique le plus fort à
      une courbe elliptique plus faible. Un hybride n'est jamais plus solide que
      sa moitié la plus faible, alors à quoi bon une moitié post-quantique au
      top&nbsp;? J'ai fini par assembler mes propres paires, avec une courbe
      aussi forte que sa partenaire post-quantique, pour le chiffrement comme
      pour les signatures.
    </p>
    <p>
      Voilà donc une première grosse différence avec la plupart de mes
      références&nbsp;: de la cryptographie post-quantique hybride (<a
        href="https://signal.org/docs/specifications/pqxdh/"
        >Signal le fait</a
      >
      pour vos conversations). Le revers de la médaille&nbsp;? Des clés plus
      grosses, des allers-retours plus lents. Youpi, des chiffres&nbsp;! Une
      signature hybride pèse 4&nbsp;759 octets, et un chiffré KEM 1&nbsp;635
      octets. Transmettre une seule clé de 32 octets à quelqu'un, signée,
      demande environ 6,5&nbsp;Ko de cérémonie post-quantique, 33 fois plus
      qu'en pré-quantique.
    </p>
    <p>
      Par conception, ça m'a mené à une autre forme de chiffrement hybride
      (c'est confus, je sais), entre chiffrement symétrique et asymétrique. Ce
      n'est pas réaliste d'utiliser la cryptographie post-quantique pour
      chiffrer chaque donnée individuellement. Les ordinateurs quantiques
      <a href="https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf"
        >ne casseront de toute évidence pas le chiffrement symétrique</a
      >
      comme
      <a href="https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-xchacha-03"
        >XChaCha20-Poly1305</a
      >, qui reste donc l'approche logique pour chiffrer chaque donnée. Le KEM
      hybride sert uniquement à produire des secrets partagés, dont on peut
      dériver des clés de chiffrement symétriques.
    </p>

    <h4>Vos clés, c'est votre mot de passe</h4>
    <p>
      Mais comment générer les clés du KEM&nbsp;? C'est un autre grand écart par
      rapport aux autres designs, avec un impact réel et assumé sur
      l'utilisabilité du logiciel final&nbsp;: j'ai décidé de dériver les clés
      du mot de passe. La plupart des autres services
      <a href="https://proton.me/support/how-is-the-private-key-stored"
        >génèrent des clés et les stockent sur leurs serveurs</a
      >, chiffrées symétriquement avec une clé dérivée de votre mot de passe.
      Jusque-là, vous vous dites peut-être que ce n'est pas si différent, et
      franchement, c'est tout mon propos&nbsp;: ça ne l'est pas.
    </p>
    <p>
      Ces services proposent ensuite un code de récupération, une phrase de
      récupération, etc. Si vous oubliez votre mot de passe, ce code de
      récupération peut toujours déchiffrer les clés que le serveur a stockées
      pour vous. Youpi&nbsp;? Eh bien, vous avez maintenant deux mots de passe à
      ne pas perdre au lieu d'un. Si vous perdez le code de récupération, les
      clés sont perdues pour toujours, et vos données avec. Le seul endroit
      vraiment sûr pour stocker un tel code, c'est un gestionnaire de mots de
      passe, parce que l'écrire sur papier ou le mettre sur votre disque non
      chiffré, c'est juste donner vos clés à n'importe quel attaquant. Donc si,
      pour atteindre le niveau de sécurité voulu, je demande aux gens de stocker
      un code dans un gestionnaire de mots de passe, autant leur imposer de
      stocker directement le mot de passe dans un gestionnaire. J'y vois
      quelques avantages évidents&nbsp;:
    </p>
    <ul>
      <li>
        Ça impose de bonnes pratiques, puisque le gestionnaire proposera un mot
        de passe fort et unique.
      </li>
      <li>
        Un seul secret doit être sauvegardé. Et pas de risque d'oublier où on
        l'a mis, on en a besoin pour chaque connexion.
      </li>
      <li>
        Ça n'embrouille personne et ne fait pas de promesses douteuses sur la
        récupération&nbsp;: votre mot de passe donne accès à vos données, et
        rien d'autre.
      </li>
      <li>
        Les clés peuvent être calculées n'importe où, du moment que vous avez le
        mot de passe. Vous ne dépendez pas du serveur pour vous envoyer les
        clés.
      </li>
      <li>
        C'est une chose de moins à stocker sur le serveur qui pourrait être
        attaquée par brute force, puisque les clés peuvent être recalculées par
        le client et n'ont donc pas besoin d'être stockées, même si vous
        utilisez l'app sur plusieurs appareils. Tout voyage avec votre mot de
        passe.
      </li>
    </ul>
    <p>
      En contrepartie, naito Wallet n'a pas de bouton «&nbsp;J'ai oublié mon mot
      de passe&nbsp;» qui permet de le réinitialiser. Il n'y a rien à
      réinitialiser. Et je soutiens que c'est moins de théâtre, parce qu'un
      service chiffré de bout en bout qui prétend pouvoir récupérer vos données
      soit possède vos clés, soit vient de créer un autre mot de passe que vous
      ne pouvez pas oublier, et donc un autre vecteur d'attaque pour voler vos
      données, et un faux sentiment de sécurité face à la perte de données.
    </p>
    <p>
      Ce sont les opinions divergentes qui font avancer l'innovation, alors
      n'hésitez pas à me dire si vous trouvez que ce n'est pas un bon compromis.
      Personnellement, je l'assume complètement.
    </p>

    <h4>Se connecter sans donner son mot de passe au serveur</h4>
    <p>
      Le principe est donc clair&nbsp;: vous choisissez un mot de passe fort, et
      l'app l'utilise pour générer une paire de clés. Mais sur les services
      classiques, vous envoyez ensuite ce mot de passe au serveur, qui le stocke
      hashé pour savoir que c'est bien vous quand vous vous connectez. Si l'app
      faisait ça, la personne qui contrôle le serveur recevrait votre mot de
      passe, et pourrait donc calculer vos clés.
    </p>
    <p>
      J'ai donc ajouté une couche de plus, similaire à
      <a href="https://blueprints.cryptpad.org/document/whitepaper/"
        >ce que fait CryptPad</a
      >&nbsp;: à partir de votre mot de passe, l'app
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_51-key-derivation"
        >dérive un secret</a
      >
      et le coupe en deux. La première moitié est votre clé maîtresse, qui sert
      à générer la paire de clés. La seconde moitié est la clé
      d'authentification, que l'app envoie au serveur. Il est mathématiquement
      impossible de retrouver le mot de passe à partir de cette seconde moitié,
      et pourtant seule une personne qui connaît le mot de passe complet peut la
      générer. Le serveur peut maintenant vous authentifier sans connaître votre
      mot de passe&nbsp;: vos clés sont en sécurité&nbsp;!
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/key-derivation.webp"
      alt="Votre mot de passe passe par une dérivation lente sur votre appareil, qui produit une clé maîtresse qui ne quitte jamais l'appareil et une clé d'authentification que le serveur stocke hashée"
      description="De votre mot de passe à vos clés, vos données seront libres"
    ></clickable-image>
    <p>
      Je stocke quand même cette clé d'authentification hashée, comme le veut la
      pratique, même si dans mon modèle de menace ça ne protège de rien, puisque
      je pars du principe que l'attaquant peut lire le trafic et connaît donc la
      clé d'authentification.
    </p>

    <h4>Partir du principe que le serveur est malveillant</h4>
    <p>
      Ça m'a déjà donné de quoi réfléchir pour le moteur de synchronisation et
      la couche métier&nbsp;: on n'allait pas pouvoir faire confiance au serveur
      pour enregistrer et livrer les données. L'intégrité doit être gérée par le
      client. Cette contrainte se marie parfaitement avec l'approche
      local-first, qui doit de toute façon marcher entièrement hors ligne. Le
      serveur devient donc un système de stockage de données centralisé, et il
      n'impose que des règles non cryptographiques, dont je dois accepter qu'un
      attaquant puisse les contourner.
    </p>
    <p>
      C'est de là que vient le
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_2-threat-model"
        >modèle de menace de l'attaquant discret</a
      >&nbsp;: je pars du principe que l'attaquant a un accès complet au
      serveur, mais évitera de casser le service, parce que ça l'empêcherait de
      récolter la moindre donnée, les gens se rendant compte qu'ils sont
      attaqués. À la place, l'attaquant modifiera le code du serveur pour
      essayer de piéger les gens et leur faire remettre leurs clés de
      chiffrement, ce qui peut se faire de plusieurs manières sur lesquelles je
      reviendrai plus tard.
    </p>
    <p>
      C'est aussi ce qui rend vos données quasi infalsifiables. Pour faire son
      travail, le serveur doit lire
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_62-plaintext-metadata"
        >quelques infos sur chaque ligne</a
      >&nbsp;: de quelle ligne il s'agit, à quel compte ou portefeuille elle
      appartient, quand elle a été modifiée pour la dernière fois, et si elle
      est supprimée. Mais ces infos sont scellées avec le contenu chiffré. Si le
      serveur déplace une transaction vers un autre compte, antidate une
      modification ou marque quelque chose comme supprimé, la ligne ne se
      déchiffre tout simplement plus sur votre appareil. Il ne peut donc pas le
      faire sans casser quelque chose et se faire remarquer, et c'est exactement
      ce que mon attaquant discret ne peut pas se permettre.
    </p>

    <h4>Pas de 2FA, pas de leurres</h4>
    <p>
      C'est aussi à cause de ce modèle de menace qu'il n'y a pas
      d'authentification à deux facteurs. La 2FA protège la connexion, mais mon
      attaquant principal n'a pas besoin de se connecter&nbsp;: il contrôle le
      serveur, détient déjà toutes les données chiffrées, et avec votre mot de
      passe, peut les déchiffrer directement. Contre les attaquants sans accès
      au serveur, la protection est très minime&nbsp;: sans le mot de passe,
      rien ne peut être lu de toute façon, même s'ils arrivaient à se faire
      passer pour vous auprès du backend. Sans votre mot de passe, ils ne
      peuvent pas non plus se faire passer pour vous auprès des autres
      utilisateurs (on y vient).
    </p>
    <p>
      Pour la même raison, j'ai abandonné le temps constant. Au début, le
      serveur répondait exactement pareil, et tout aussi vite, qu'un compte
      existe ou non. Mais une fois qu'on commence, chaque endpoint doit renvoyer
      des fausses données crédibles et stables pour les comptes qui n'existent
      pas (sels, clés publiques, etc. etc.). Ça ajoutait beaucoup de complexité
      au backend, ralentissait toutes les requêtes, et protégeait contre le même
      pas grand-chose que la 2FA. Comme je l'avais écrit dans mes notes à
      l'époque, ça «&nbsp;a l'air fun, mais encore une fois, ça ne sert pas
      notre modèle de menace&nbsp;». Ça n'en vaut juste pas la peine pour naito
      Wallet.
    </p>

    <h4>Savoir qui est qui</h4>
    <p>
      En plus du chiffrement, il me fallait aussi un moyen pour que les gens
      sachent qui a créé une donnée. C'est le rôle des signatures. Une paire de
      clés KEM ne peut rien signer, donc l'app génère en fait une deuxième paire
      de clés rien que pour signer, elle aussi en hybride post-quantique.
    </p>
    <p>
      Comme je savais déjà que l'app visée allait partager des données entre
      plusieurs comptes, il fallait partager les clés publiques&nbsp;: la clé
      publique de chiffrement peut simplement être signée avec la clé privée de
      signature, donc ça c'est facile. Si le serveur essaie de servir une autre
      clé, la signature est fausse. La partie délicate, c'est&nbsp;: comment
      partager la clé publique de signature de manière à ce que le serveur ne
      puisse pas la remplacer, alors que c'est lui qui la distribue&nbsp;?
    </p>
    <p>
      Là, je me suis inspiré de la
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_72-greeting-links-and-fingerprint-verification"
        >vérification hors bande</a
      >
      de Signal. Le lien de salutation ou le QR code dans naito Wallet vous
      permet de partager l'empreinte de votre clé publique de signature par un
      canal sûr&nbsp;: en personne avec le QR code, ou via une app de messagerie
      de confiance avec le lien. La personne qui le reçoit récupère la clé sur
      le serveur, et vérifie l'empreinte elle-même, ce qui empêche le serveur
      d'en envoyer une fausse. À partir de là, elle peut valider toutes vos
      données et vos clés. La procédure doit aussi être faite dans l'autre sens,
      pour que vous sachiez quelles clés sont les siennes.
    </p>
    <p>
      Mon proof of concept a d'ailleurs commencé avec des empreintes
      visuelles&nbsp;: des numéros de sécurité façon Signal, et même une liste
      faite main de 1&nbsp;024 emojis (style appels Telegram). Je les ai
      abandonnées, et
      <a href="https://signal.org/blog/safety-number-updates/">Signal aussi</a>.
      On s'est tous les deux rendu compte, chacun de notre côté, que ce n'est
      pas nécessaire&nbsp;: le lien et le QR code contiennent déjà la preuve,
      donc pas besoin de lire quoi que ce soit à la main. Un code court qu'on
      peut lire à voix haute a aussi moins de bits de sécurité, donc il serait
      plus facile à attaquer. En comparaison, l'approche du lien et du QR code
      est très solide, et plus fluide.
    </p>
    <p>
      Chaque personne peut ensuite enregistrer l'autre comme utilisateur connu.
      La liste des utilisateurs connus est chiffrée avec une clé que seule la
      personne qui la possède a (elle aussi dérivée de son mot de passe), donc
      même si le serveur la stocke et la distribue, il ne peut ni la lire ni la
      modifier.
    </p>
    <p>
      À chaque fois que quelqu'un change de mot de passe, ses clés changent, et
      cette vérification doit donc être refaite.
    </p>
    <p>
      C'est là que se trouve un gros
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_10-residual-risks"
        >point de friction restant</a
      >
      du design&nbsp;: le serveur ne peut pas forger un utilisateur connu, mais
      il peut servir une version plus ancienne, et authentique, d'un utilisateur
      connu que vous avez enregistré par le passé. Il n'y a aucun moyen de
      «&nbsp;dévérifier&nbsp;» une clé que vous avez vérifiée un jour. Si
      l'attaquant apprend le mot de passe de quelqu'un, et que cette personne se
      rend compte de la fuite et le change, l'attaquant pourrait simplement ne
      pas servir la nouvelle clé, et continuer à servir l'ancienne. Pour réduire
      ce risque, j'ai ajouté un numéro de version et la date de vérification à
      tous les utilisateurs connus, pour essayer de rendre évident tout retour
      en arrière d'une entrée. Les appareils de confiance gardent aussi les
      dernières entrées qu'ils ont vues, et ont très peu de chances de se faire
      avoir par le serveur.
    </p>

    <h4>Partager un portefeuille</h4>
    <p>
      Ça couvre donc les clés, et savoir quelle clé appartient à qui. Pour
      chiffrer des données partagées entre plusieurs personnes, une clé est
      générée pour un domaine, un peu comme
      <a href="https://cdn.filen.io/whitepaper.pdf">le partage chez Filen</a>.
      Dans naito Wallet, le domaine de chiffrement est le portefeuille, qui
      devient l'unité de partage&nbsp;: tout ce qui est dans ce portefeuille est
      chiffré avec cette clé, donc tout est partagé d'un coup. Quiconque a la
      clé peut lire le contenu et y écrire des lignes valides.
    </p>
    <p>
      J'aurais pu implémenter un système plus complexe comme CryptPad, où chaque
      personne signe ses modifications et chaque client peut décider si cette
      personne avait le droit de les faire. Mais pour naito Wallet, comme vous
      ne partagez qu'avec des personnes de confiance, j'ai décidé de faire
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_82-read-and-write-access"
        >respecter les droits de lecture et d'écriture côté serveur</a
      >. Ça veut seulement dire qu'une personne que vous connaissez et avec qui
      vous partagez un portefeuille pourrait, si elle compromettait le serveur,
      modifier votre portefeuille qu'elle avait déjà le droit de lire. Ça
      ressemble plus à une blague qu'à un scénario d'attaque sérieux. En échange
      de cette simplification, j'ai pu garder le chiffrement des portefeuilles
      efficace, donc rapide sur tous les appareils. Signer chaque transaction
      aurait vite pu devenir impossible, surtout avec des signatures
      post-quantiques (pour rappel, 4&nbsp;759 octets chacune). Cette
      simplification est donc un compromis acceptable pour la logique de
      l'application, et pour permettre la cryptographie post-quantique.
    </p>

    <h4>Mettre quelqu'un dehors</h4>
    <p>
      Comme vous partagez la clé de chiffrement, pour assurer la sécurité
      post-compromission, retirer l'accès de quelqu'un ou changer votre mot de
      passe implique de
      <a
        href="https://naito.one/fr/wallet/docs/security-and-privacy/security-whitepaper#_83-revocation-and-key-rotation"
        >remplacer la clé</a
      >. Remplacer la clé d'un gros portefeuille, c'est rechiffrer chaque ligne.
      Ça a été testé en profondeur plus tard avec la vraie logique métier, pour
      que ça ne prenne pas trop de temps&nbsp;: environ 2 secondes pour
      10&nbsp;000 transactions, et 11 secondes pour 50&nbsp;000, sur un ordi
      portable. Mais le fait est là, et ça a poussé encore plus vers un simple
      chiffrement symétrique des lignes, sans signature.
    </p>
    <p>
      Petit point vocabulaire avant la suite. La confidentialité persistante
      (forward secrecy), c'est quand une clé volée aujourd'hui ne peut pas
      ouvrir ce qui a été écrit avant. La sécurité post-compromission, c'est
      quand une clé volée aujourd'hui ne marche plus sur ce qui est écrit après
      que vous avez réglé la fuite.
    </p>
    <p>
      Il n'y a pas de confidentialité persistante dans le design, parce que le
      serveur détient tout l'historique des données et doit pouvoir le
      transmettre à un de vos nouveaux appareils, qui, rien qu'avec votre mot de
      passe, doit pouvoir le déchiffrer. Dans ce sens, un attaquant qui a fait
      une copie de la base de données chiffrée à n'importe quel moment, et
      apprend plus tard votre mot de passe, pourra toujours lire cette copie de
      la base de données. Seule la sécurité post-compromission est assurée, et
      seulement si vous apprenez que votre mot de passe a fuité et que vous le
      changez. Tout ce qui est écrit ensuite est sous de nouvelles clés.
    </p>
    <p>
      J'ai écarté l'approche de chaînage de clés de Filen. Son idée est d'éviter
      de tout rechiffrer, ce qui se comprend quand on peut avoir des téraoctets
      de données. Les nouvelles données sont chiffrées avec la nouvelle clé, et
      tout le reste reste sous la clé précédente, qui peut, en chaîne, être
      retrouvée à partir de la nouvelle clé. Ça n'offre qu'une sécurité
      post-compromission partielle&nbsp;: seules les données écrites après sont
      en sécurité. Avec leur approche, un attaquant qui ne récupère une copie de
      la base de données que bien après que vous ayez changé votre mot de passe
      peut quand même déchiffrer la plupart de vos données. Dans le cas de naito
      Wallet, si l'attaquant n'avait pas de copie de la base de données avant
      que vous changiez votre mot de passe, et qu'il en récupère une plus tard,
      il ne peut rien lire. Chez Filen, je trouve que ça crée un faux sentiment
      de sécurité quand on change ses clés, puisque les anciennes clés
      déchiffrent toujours toutes les données qui n'ont pas bougé.
    </p>
    <p>
      Mais ça ne change rien pour naito Wallet, puisque dans mon modèle de
      menace, l'attaquant a accès au serveur et a donc toujours une sauvegarde
      de la base de données chiffrée sous la main. C'est pour ça que, même si
      mon design est meilleur que celui de Filen, je ne peux revendiquer que la
      sécurité post-compromission, et pas la confidentialité persistante comme
      Signal, par exemple.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/old-password.webp"
      alt="Frises des données lisibles par quelqu'un qui détient votre ancien mot de passe, pour naito Wallet, le chaînage de clés de Filen, et Signal"
      description="Ce que peut lire quelqu'un qui détient votre ancien mot de passe, selon mon modèle de menace et un modèle plus courant"
    ></clickable-image>
    <p>
      Signal ne stocke l'historique complet que sur votre natel, et l'envoie
      (chiffré) entre vos appareils. Pendant les conversations, les clés
      changent souvent (le «&nbsp;ratchet&nbsp;»), donc quelqu'un qui intercepte
      une clé ne lit que les quelques messages autour de ce moment, rien avant,
      rien après. Ça, c'est de la vraie confidentialité persistante et de la
      vraie sécurité post-compromission, que je n'ai pas implémentées, parce que
      ça empêcherait une fonctionnalité que je voulais&nbsp;: que l'app marche
      sur n'importe quel appareil, sans devoir avoir un autre appareil en ligne
      pour partager l'historique. Dans ce sens, le serveur sert aussi de
      sauvegarde, ce qui est une chouette fonctionnalité à avoir en échange.
    </p>

    <h4>La faille de toutes les apps web</h4>
    <p>
      Il y a une attaque qu'aucune de ces mesures ne peut arrêter, et c'est le
      plus gros risque restant pour naito Wallet, comme pour n'importe quelle
      app web chiffrée de bout en bout&nbsp;: dans le navigateur, notre serveur
      vous envoie le code de l'app à chaque fois que vous l'ouvrez. Un serveur
      compromis pourrait vous envoyer une version modifiée qui récupère votre
      mot de passe pendant que vous le tapez. Aucune protection dans l'app ne
      peut empêcher ça, puisque la version modifiée remplacerait aussi cette
      protection.
    </p>
    <p>
      Les apps mobiles bouchent déjà ce trou&nbsp;: votre natel vérifie la
      signature de chaque mise à jour. Pour le navigateur, on prévoit de
      supporter
      <a href="https://webcat.tech">WEBCAT</a>, un projet de la Freedom of the
      Press Foundation. Avec son extension Firefox installée, votre navigateur
      vérifie chaque fichier de l'app par rapport à une liste qu'on signe et
      qu'on publie dans un registre public, et bloque l'app si un fichier ne
      correspond pas. Une version modifiée devrait alors être publiée là où tout
      le monde peut la voir, et ça, encore une fois, c'est exactement ce que mon
      attaquant discret ne peut pas se permettre.
    </p>

    <h3>Le moteur de synchronisation</h3>
    <p>
      Cette deuxième partie sera moins longue. Avec ce joli prototype de
      chiffrement, qui fixait déjà quelques exigences sur le fonctionnement de
      l'app, j'ai commencé un proof of concept séparé, rien que pour la
      synchronisation. J'ai rapidement testé quelques solutions toutes faites,
      comme
      <a href="https://www.powersync.com">PowerSync</a>, mais aucune n'avait la
      flexibilité nécessaire pour caser ma couche de chiffrement maison au
      milieu, et la couche de chiffrement est la partie la plus importante de
      tout ça.
    </p>
    <p>
      Il fallait aussi réfléchir à comment synchroniser l'interface avec la
      source de données. Dans mon proof of concept de la logique métier, j'avais
      utilisé
      <a href="https://pouchdb.com">PouchDB</a>, une implémentation côté client
      de <a href="https://couchdb.apache.org">CouchDB</a>, qui est une base de
      données NoSQL qui tient dans l'IndexedDB du navigateur. Elle permettait
      des requêtes en direct qui mettaient à jour l'interface, donc changer de
      page ou de filtre chargeait instantanément les données depuis la base.
      Elle était par contre lente pour insérer de nouvelles choses, avait une
      intégrité médiocre (c'est du NoSQL après tout, chacun ses points forts),
      et j'avais abandonné quand il a fallu trouver un moyen de la synchroniser
      avec authentification il y a deux ans. Cette fois, j'y ai jeté un œil
      rapide, et je me suis rendu compte que là aussi, ce serait galère
      d'implémenter le chiffrement au milieu, en plus d'écritures toujours trop
      lentes à mon goût.
    </p>
    <p>
      Une autre exigence, c'était que le backend puisse pousser en direct les
      changements des autres appareils. Ça veut dire une couche backend qui
      reçoit des signaux d'une base de données, et une couche frontend qui
      reçoit des signaux d'une base de données. En plus, le schéma allait être
      très similaire des deux côtés, puisqu'ils stockent essentiellement la même
      chose. Et enfin, je devais implémenter une sorte de système de résolution
      de conflits, qui devait lui aussi marcher exactement de la même manière
      dans la base de données du frontend et dans celle du backend. Mon choix
      évident pour le backend était PostgreSQL, parce que c'est juste ce qui se
      fait de mieux, et qu'il a des notifications intégrées quand des choses
      changent, ainsi que des fonctions avec lesquelles on peut gérer la
      résolution de conflits, que je voulais implémenter avec un simple
      last-write-wins (la dernière écriture gagne).
    </p>
    <p>
      C'est là que j'ai découvert <a href="https://pglite.dev">PGlite</a>, qui
      est PostgreSQL compilé en WASM, et qui tourne sur le client. Génial&nbsp;!
      Ça a même corrigé gratuitement un des bugs de l'ancien prototype&nbsp;: le
      prototype stockait le solde de chaque compte à des moments intermédiaires
      pour afficher efficacement les totaux et les graphiques, et le solde
      dérivait parfois. Maintenant, un solde, c'est une simple requête de
      somme&nbsp;: il ne peut jamais dériver, est toujours à jour, et se calcule
      super vite.
    </p>
    <p>
      Voilà donc la stack finale du moteur de synchronisation&nbsp;: une base de
      données PostgreSQL côté backend, un backend (Encore en l'occurrence, j'y
      reviens juste après), un frontend (Nuxt) et une base de données PostgreSQL
      côté frontend. Les bases de données partagent les mêmes triggers de
      résolution de conflits, donc la cohérence est garantie, hors ligne comme
      en ligne.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/sync-stack.webp"
      alt="Les pages de l'app lisent depuis PGlite sur votre appareil, le moteur de synchro envoie des lignes chiffrées par WebSocket à Encore, qui les stocke dans PostgreSQL et les pousse vers vos autres appareils"
      description="La stack de synchro : Postgres aux deux bouts, avec les mêmes triggers"
    ></clickable-image>
    <p>
      Le last-write-wins est implémenté avec une colonne qui stocke quand une
      modification a été faite, et les lignes sont supprimées en douceur (soft
      delete) avec un indicateur de suppression. Une suppression n'est qu'une
      modification comme une autre. Chaque ligne a un UUID. Quand le client ou
      le serveur reçoit une ligne, si une autre ligne avec le même UUID existe,
      il garde simplement celle qui a été écrite en dernier. Ça gère très
      proprement le travail sur plusieurs appareils, certains en ligne et
      d'autres hors ligne. En ligne, l'autre appareil a déjà votre modification,
      donc rien n'est perdu. Le seul cas où vous pourriez perdre quelque chose,
      c'est si vous modifiez une partie d'une transaction hors ligne, disons la
      date, puis, avant que cet appareil repasse en ligne, vous modifiez le
      montant depuis un autre appareil. Quand le conflit se résout, la
      modification du montant gagne, et la date revient à l'ancienne valeur. Le
      last-write-wins se fait par ligne, pas par colonne. Le faire par colonne
      voudrait dire que seul le frontend peut garantir l'intégrité, puisque les
      colonnes sont chiffrées et que le backend ne les voit jamais. Ici,
      frontend et backend se mettent d'accord de manière bien orchestrée. Vu
      l'usage de naito Wallet (des gens surtout en ligne, des portefeuilles
      partagés surtout pour la consultation, des transactions existantes
      rarement modifiées), cette méthode de résolution de conflits est
      absolument parfaite&nbsp;: ultra rapide, résistante aux erreurs et aux
      répétitions.
    </p>
    <clickable-image
      src="/images/articles/2026-12-22-popping-the-hood-on-naito-wallet/last-write-wins.webp"
      alt="Un natel modifie la date d'une transaction hors ligne à 10:00, un ordi modifie son montant à 10:05, et quand le natel repasse en ligne, la version plus récente de l'ordi gagne sur les deux appareils"
      description="La dernière écriture gagne, par ligne : la modification du montant reste, celle de la date est perdue"
    ></clickable-image>
    <p>
      Le moteur de synchronisation lui-même est passé par plusieurs itérations.
      J'ai d'abord voulu faire un truc malin, en faisant écouter à chaque page
      uniquement les changements de données dont elle avait vraiment besoin. Au
      final, ça a rendu le moteur de synchronisation beaucoup plus complexe, et
      moins efficace. Le design final est donc très simple&nbsp;: une connexion
      par portefeuille. Il n'y a pas de réglage pour choisir ce qui est
      disponible hors ligne (comme dans les itérations précédentes), tout l'est
      toujours, et ça reste efficace.
    </p>
    <p>
      La suppression de l'écho a été un autre gros défi&nbsp;: quand votre
      appareil envoie une modification, le serveur l'annonce à tous les
      appareils à l'écoute, y compris le vôtre, qui vient de l'envoyer. Le
      last-write-wins rendait déjà ça inoffensif pour l'intégrité des données,
      mais ça doublait le trafic de chaque envoi. Un remplacement de clé
      envoyait tout le portefeuille, et le recevait entièrement en retour. Se
      débarrasser de l'écho, c'était donc une question d'optimisation et de
      réduction du trafic.
    </p>
    <p>
      Maintenant, un petit mot sur les stacks entre les bases de données. Le
      backend, c'est
      <a href="https://encore.dev">Encore</a>. Je l'ai choisi parce qu'il
      permettait de faire une image Docker et de déployer moi-même, même si leur
      truc principal, c'est de déployer sur leur cloud, que je n'ai jamais
      utilisé. C'est très simple et ce n'est pas dans mes pattes, pas
      grand-chose à dire. Ah oui, il existe en version Go et en version
      TypeScript. Devinez laquelle j'ai choisie. Comme une partie du code est
      partagée entre le frontend et le backend, c'était parfaitement logique
      d'avoir toute la codebase en TypeScript. Le frontend utilise
      <a href="https://nuxt.com">Nuxt</a>, que je préfère toujours à Vue seul,
      même pour une single-page app, parce qu'il est facile à étendre, a des
      middlewares, et permet de faire le rendu serveur d'une partie seulement de
      l'app, ce qui ici avait du sens pour que les pages d'accueil,
      d'inscription et de connexion se chargent encore plus vite.
    </p>
    <p>
      Dans le frontend, tous les onglets partagent une seule base de données.
      Elle tourne dans un worker d'un onglet, élu comme leader, et les autres
      onglets lui envoient leurs requêtes. Quand cet onglet se ferme, un autre
      prend le relais. C'est ce qui permet à plusieurs onglets de marcher sans
      accroc. Un service worker met toute l'app en cache hors ligne, ce qui la
      rend vraiment local-first&nbsp;: une fois que vous l'avez chargée, vous
      pouvez continuer à la charger même sans internet.
    </p>
    <p>
      Et pour les apps mobiles, bon, je n'allais pas réinventer la roue. Ce sont
      des webviews joliment intégrées de la même codebase, avec la même base de
      données PostgreSQL. Il y a eu beaucoup de tests et d'optimisation pour que
      ça marche bien sur natel et sur les appareils lents. Par exemple, j'ai dû
      écrire mon propre système de requêtes en direct, qui a fait passer l'app
      d'inutilisable sur les appareils lents à ultra rapide, au niveau des
      ordinateurs de bureau. J'ai aussi rendu l'enregistrement de la base de
      données sur l'appareil beaucoup moins coûteux. L'app met un peu plus de
      temps à charger qu'une app mobile native ou qu'une app web qui utilise
      directement IndexedDB, ce que j'ai accepté, parce que toute la puissance
      de Postgres dans tout l'écosystème en vaut largement la peine. Une
      limite&nbsp;: sur les vieux natels avec des webviews 32 bits et peu de RAM
      libre, les apps mobiles pourraient ne pas réussir à charger. Mais c'est
      pareil dans Chrome sur ces appareils. Bizarrement, mais heureusement,
      Firefox Mobile fait tourner l'app web à merveille sur les mêmes appareils.
    </p>

    <h3>Conclusion</h3>
    <p>
      Je crois que j'ai fait le tour de ce que je voulais raconter. J'espère que
      c'était intéressant à lire, que ça vous a donné un aperçu de comment naito
      Wallet fonctionne et de la quantité de travail qu'il y a derrière, et des
      idées sur ce qui est possible et ce que vous devriez attendre des apps que
      vous utilisez en matière de sécurité. Je n'ai rien inventé ici&nbsp;:
      comme d'habitude avec moi, j'ai creusé à fond, trouvé le meilleur de ce
      que l'humanité a accompli, et assemblé tout ça en quelque chose de malin
      et d'efficace, sans faire passer le profit en premier.
    </p>
    <p>
      Pour mettre quelques chiffres sur cette quantité de travail&nbsp;: l'app
      elle-même, c'est 442 commits et environ 1&nbsp;600 tests, en 15 semaines.
      Et ce n'est pas tout, puisque ça ne compte pas le prototype de 2024, le
      proof of concept de la synchro, ni tout le temps passé à réfléchir au
      système de chiffrement, qui est beaucoup plus dur à compter. Et puis
      ensuite il y a le travail administratif monstre qui est nécéssaire pour
      déployer et vendre une telle application dans le monde entier. Au secours.
    </p>
    <p>
      Les
      <a href="https://github.com/naito-one/one.naito.wallet">sources</a> sont
      publiques (sous
      <a href="https://fsl.software">Functional Source License</a>, et chaque
      version passe sous Apache 2.0 deux ans plus tard), et tout ce qui est dans
      cet article est expliqué en détail dans
      <a href="https://naito.one/fr/wallet/docs/security-and-privacy"
        >la documentation</a
      >, si vous voulez creuser plus loin. N'hésitez pas à poser vos questions
      ou à laisser vos retours en dessous, je répondrai à tout ce que je peux.
      Et si vous trouvez une faille de sécurité dans mon design, j'apprécierais
      que vous la signaliez sur la
      <a href="https://naito.one/fr/support">page de support</a>. Je prévois de
      lancer un programme de bug bounty si l'app marche bien et que j'ai un peu
      d'argent de côté, et de financer un audit de sécurité externe de toute
      l'app.
    </p>
    <p>
      naito Wallet est disponible dès maintenant,
      <a href="https://wallet.naito.one">allez le tester</a> et pensez à vous
      abonner pour soutenir mon travail. Rassurez-vous, je ferai encore plein de
      logiciels et machines géniales une fois passé le rush de la sortie de
      naito Wallet.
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
      article: articles.fr['2026-12-22-sous-le-capot-de-naito-wallet'],
    }
  },
}
</script>
