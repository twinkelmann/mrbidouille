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
    <p>Salut&nbsp;! Ça fait un bail&nbsp;! Six ans et demi pour être exact.</p>
    <p>
      D'abord, la petite update obligatoire sur les voitures&nbsp;: ma
      <s>passion</s> obsession pour la Lexus IS200 est toujours aussi forte,
      tellement forte qu'aujourd'hui j'en ai trois. Deux roulent tranquillement,
      et la troisième est le sujet d'une expérience un peu fifou (plus de
      puissance, mais pas de la manière habituelle) que j'espère pouvoir vous
      montrer vers mi-2027.
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/3-cars.jpg"
      alt="Les trois Lexus IS200"
      description="Oui, elles sont toutes bleues. La numéro 1 c'est l'expérimentale, et vous n'avez pas encore le droit de voir sous son capot (inexistant)"
    ></clickable-image>

    <h3>Un peu de contexte pour cet article</h3>
    <p>
      Bon, ce blog n'a jamais été prévu pour parler que de voitures. Il parle de
      tous mes intérêts spécifiques, du software au hardware en passant par les
      véhicules et l'habitat. Officiellement, je suis développeur, et c'était un
      super choix, vu que c'était censé être un métier qui permet de gagner
      assez pour financer des projets un peu fous comme les miens. Mais comme on
      l'a tous vu, dans plein de domaines, trouver du boulot en 2026 c'est
      quasiment impossible. Ces dernières années, non seulement je n'ai pas pu
      continuer mes projets faute de sous, mais je commençais même à ne plus
      avoir de quoi payer, genre, la bouffe. Et le logement. Trop bien.
    </p>

    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/me-explaining.jpg"
      alt="Moi, en train de faire bip bip boop dans la Lexus expérimentale"
      description="Moi, en train de faire bip bip boop dans la Lexus expérimentale"
    ></clickable-image>

    <h3>Mon histoire avec les apps de suivi des dépenses</h3>
    <p>
      Il y a quelques années, j'utilisais une app de suivi des dépenses sur mon
      natel Android, que mon cerveau autiste adorait, parce que je pouvais voir
      des graphiques complets de comment je dépensais mon argent. À l'époque, je
      n'étais pas spécialement dans la galère, c'était vraiment juste parce que
      j'adorais noter méticuleusement mes dépenses et voir tous les détails.
      Deux choses se sont passées à ce moment-là&nbsp;: j'en avais marre que
      Google gère ma vie privée, et je voulais voir mes dépenses sur mon
      ordinateur.
    </p>
    <p>
      Se débarrasser de Google, ça voulait dire installer une ROM custom sur mon
      natel, ce que j'ai fait, mais du coup l'app ne marchait plus, parce que
      pour une raison obscure elle avait besoin des services Google pour tourner
      (classique). En plus, elle avait bien une version desktop, mais il lui
      manquait plein de fonctionnalités par rapport à l'app, elle était moche,
      et elle ne se synchronisait pas en temps réel. Le coup de grâce, c'est que
      l'app devenait de plus en plus lourde avec ses emails, ses notifications
      push et ses popups pour me faire acheter la version premium, lui laisser
      une note ou découvrir d'autres offres partenaires à la con que je n'avais
      pas demandées.
    </p>
    <p>
      C'est là que j'ai décidé de faire ma propre app de suivi des dépenses,
      inspirée des meilleures fonctionnalités de celle que j'utilisais
      jusque-là. Je suis allé assez loin&nbsp;: j'avais un truc qui marchait
      plutôt bien et qui pouvait importer les quelques années de données que
      j'avais déjà saisies dans l'ancienne app. Mais, comme souvent avec mes
      projets, je suis arrivé à un point du développement où la complexité de la
      prochaine étape dépassait mon envie de continuer. J'ai arrêté avant
      d'implémenter la synchronisation, ce qui veut dire que mes données étaient
      sur mon ordinateur, plus sur mon natel, et du coup j'ai petit à petit
      arrêté de l'utiliser.
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/wallet-prototype.jpg"
      alt="À quoi ressemblait le prototype de Wallet"
      description="À quoi ressemblait le prototype de Wallet"
    ></clickable-image>

    <h3>C'est quoi, naito Wallet</h3>
    <p>
      Deux ans plus tard, alors que j'essaie de vendre mon âme pour trouver un
      job, je retombe sur le projet Wallet à moitié fini. Il lui manque plein de
      fonctionnalités, et l'interface est loin d'être aboutie, mais il y a du
      potentiel. En plus, quelqu'un de très proche me dit attendre que je le
      termine&nbsp;: cette personne utilisait la même app que moi des années
      avant, et se cassait les dents sur les mêmes problèmes énervants. En
      parallèle, je bosse sur le proof of concept d'une base de données de
      membres chiffrée de bout en bout, où on ne peut pas faire confiance au
      serveur, mais où on doit quand même stocker des données personnelles très
      sensibles que plusieurs personnes doivent pouvoir consulter et modifier.
      Ce projet finit à la poubelle, et je me retrouve avec deux trucs
      intéressants&nbsp;:
    </p>
    <ol>
      <li>
        Un proof of concept complètement fonctionnel de génération de clés de
        chiffrement et de signature post-quantiques, combinée à un système pour
        partager des données chiffrées entre plusieurs comptes.
      </li>
      <li>
        La logique métier pas terminée d'une app de gestion d'argent local-first
        et multiplateforme.
      </li>
    </ol>
    <p>
      C'est là que ma bestie (qui partage certains de mes projets les plus fous)
      me dit «&nbsp;Ça pourrait financer la maison&nbsp;», et que je réponds
      «&nbsp;Quelqu'un a sûrement déjà fait ça&nbsp;». J'avais tort.
    </p>
    <aside>
      «&nbsp;Ça pourrait financer la maison&nbsp;» - ma bestie<br />«&nbsp;Quelqu'un
      a sûrement déjà fait ça&nbsp;» - moi, qui avais tort
    </aside>
    <p>
      Personne n'a fait d'app de suivi des dépenses chiffrée de bout en bout.
      Personne ne se soucie vraiment de nos données. Plus je testais d'apps
      concurrentes, plus je me rendais compte à quel point elles étaient bof, et
      qu'elles voulaient toutes se connecter à ma banque, me spammer d'emails et
      de notifications, mettre les fonctionnalités les plus basiques derrière un
      paywall, avaient une expérience desktop horrible et pas de vraie
      synchronisation.
    </p>
    <aside>
      Personne n'a fait d'app de suivi des dépenses chiffrée de bout en bout.
      Personne ne se soucie vraiment de nos données.
    </aside>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/wallet-devices.jpg"
      alt="naito Wallet sur un ordinateur et un natel"
    ></clickable-image>
    <p>
      Donc voilà, c'est ça naito Wallet&nbsp;: suivi de dépenses chiffré de bout
      en bout, pour les masses. J'ai fait la première app qui protège vraiment
      vos données, parce qu'en tant qu'opérateur, je ne peux mathématiquement
      rien lire. L'app est faite pour marcher d'abord hors ligne, sur n'importe
      quel appareil, et si vous êtes connecté à internet, elle se synchronise en
      temps réel avec vos autres appareils ou avec vos (business) partenaires.
      L'app web est gratuite, pour toujours, sauf la synchronisation, parce que
      c'est elle qui me coûte de l'infrastructure. Il y a un APK open source
      pour votre ROM custom Android, pour une expérience un peu plus native
      (même si l'app web marche aussi sur natel), et elle sera bientôt sur le
      Play Store et l'App Store, surtout parce que j'ai besoin de sous (les apps
      des stores n'ont pas de version gratuite).
    </p>
    <aside>
      En tant qu'opérateur, je ne peux mathématiquement lire aucune de vos
      données.
    </aside>
    <p>
      Je sortirai un deuxième article dans une semaine environ, sur les détails
      techniques croustillants de naito Wallet.
    </p>

    <h3>Appel aux beta testeurs</h3>
    <p>
      Là vous vous dites «&nbsp;Waw, ça a l'air cool, je peux tester là
      maintenant&nbsp;?&nbsp;», et la réponse c'est «&nbsp;Oui,
      volontiers&nbsp;!&nbsp;». C'est même tout le but de cet article.
    </p>
    <p>
      Du 15.12.2026 au 22.12.2026, on fait une Beta ouverte. L'app est déjà
      passée par une Alpha fermée avec quelques testeurs QA. Toutes les
      fonctionnalités sont là et elle est prête pour le lancement. Le but de la
      Beta, c'est de la mettre dans beaucoup plus de mains et de voir si on peut
      encore corriger des bugs avant le lancement officiel. Pendant la Beta, il
      y a un bouton en plus en haut à gauche de l'écran pour exporter rapidement
      les logs et contacter le support (pour signaler des bugs ou faire des
      retours).
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/support-button.jpg"
      alt="Le bouton de la Beta en haut à gauche de l'app"
      description="Le bouton bleu n'est là que pendant la Beta, pour exporter les logs et contacter le support"
    ></clickable-image>
    <p>
      Ça me ferait vraiment plaisir que vous participiez à la Beta. Et si mon
      blog vous a déjà été utile, et/ou si vous aimez l'app (ce qui sera le cas,
      j'en suis sûr, je suis très fier de ce que j'ai fait), notez la date et
      abonnez-vous à naito Wallet quand elle sort le 22.12.2026, et parlez-en à
      tous vos potes et à votre famille. On va faire une campagne de pub, mais
      rien ne vaut des gens qui trouvent vraiment l'app bien et qui en parlent à
      leurs proches.
    </p>
    <aside>
      Rejoignez la Beta sur
      <a href="https://naito.one/wallet">naito.one/wallet</a>
    </aside>
    <p>
      Pour vous remercier d'être parmi les premiers et de signaler des problèmes
      pendant la Beta, les 15 premières personnes qui s'inscrivent ont 3 mois
      gratuits. Personne d'autre ne peut s'inscrire pendant cette semaine, donc
      soit vous essayez l'app hors ligne (sans compte), soit vous attendez le
      22.12.2026 si toutes les places de la Beta sont déjà prises&nbsp;!
    </p>
    <aside>
      Les 15 premières personnes qui s'inscrivent ont 3 mois gratuits.
    </aside>
    <p><br /></p>
    <p>
      Merci mille fois pour votre soutien, ça compte énormément pour moi. Je
      reviens bientôt avec d'autres projets fous. Je ne m'arrête pas là, alors
      achetez l'app pour me soutenir&nbsp;! Avec votre soutien financier, je
      vais faire d'autres apps que personne ne s'est donné la peine de faire,
      finir mon projet de voiture inspirant et partager tous les détails sur ce
      blog, puis passer à la construction d'habitats à bilan carbone et
      énergétique négatif (et partager tous les détails sur ce blog hihi).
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
      article: articles.fr['2026-12-16-pourquoi-j-ai-cree-naito-wallet'],
    }
  },
}
</script>
