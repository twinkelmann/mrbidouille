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
    <p>Hey! Long time no see! Six and a half years to be exact.</p>
    <p>
      A quick mandatory update on the cars, first: my <s>passion</s> obsession
      for the Lexus IS200 is still strong, so strong that today I have three of
      them. Two are happily driving around, and the third is the subject of a
      very exciting experiment (more power, not the usual way) which I hope to
      share with you mid-2027.
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/3-cars.jpg"
      alt="The three Lexus IS200"
      description="Yes they're all blue. Number 1 is the experiment, and you don't get to see under it's non-existent hood yet"
    ></clickable-image>

    <h3>Quick context for this article</h3>
    <p>
      Now this blog was never going to be purely about cars, it's about all of
      my special interests, from software to hardware to vehicles to housing. My
      official qualification is software developer, and that was a great choice
      since it was supposed to be a job that allows you to make enough money to
      finance crazy projects such as mine. But as I'm sure we've all seen, in
      many fields, finding work in 2026 is near impossible. Over the last few
      years, not only have I not been able to continue my projects for lack of
      funding, I was even starting to not have funding for like food. And
      housing. Fun.
    </p>

    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/me-explaining.jpg"
      alt="Me, bip bip booping inside the experimental Lexus"
      description="Me, bip bip booping inside the experimental Lexus"
    ></clickable-image>

    <h3>My journey with money tracking apps</h3>
    <p>
      A few years ago, I was using a money tracking app on my Android phone,
      which my autistic brain really loved, cause I could see complete charts of
      how I was spending my money. At the time, I wasn't in a particularly tough
      spot, so it was really just because I loved meticulously recording my
      expenses and seeing the details. Two things happened around that time: I
      had enough of having Google manage my personal life, and I wanted to see
      my expenses on my computer.
    </p>
    <p>
      Getting rid of Google meant installing a custom ROM on my phone, which I
      did, but now that money tracking app was broken because for some reason it
      required Google Services to run (typical). Also, it had a desktop version,
      but it was severely lacking in features compared to the app, was ugly, and
      wasn't syncing in real-time. What tied the noose is that the app was
      becoming more and more annoying about emails, push notifications, and
      popups to ask me to buy their premium version, rate them or explore other
      bullshit partner offers I didn't ask for.
    </p>
    <p>
      That's when I decided to make my own money tracking app, inspired by the
      best features of the one I'd been using until now. I got pretty far,
      having something that worked quite well and could import the few years of
      data I already had entered in the old app. But, as is usually the case
      with my projects, I hit a point in the development where the complexity of
      the next task did not match my enthusiasm to continue. I stopped
      developing it before implementing the synchronization, meaning at this
      point I had my data on my computer, not on my phone any more, and
      therefore I slowly stopped using it.
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/wallet-prototype.jpg"
      alt="What the Wallet prototype looked like"
      description="What the Wallet prototype looked like"
    ></clickable-image>

    <h3>What is naito Wallet</h3>
    <p>
      Two years later, trying to sell my soul to get a job, I stumble on the
      half-finished Wallet project again. It's missing many features, and the
      interface is far from polished, but it has potential. A good friend of
      mine also mentions that they were waiting for me to finish it, since they
      had been using the same money tracking app as I had been using years
      before, and were hitting the same annoying issues as me. At the same time,
      I'm working on the proof of concept of an end-to-end encrypted members
      database, where we cannot trust the server, yet still need to store very
      sensitive personal data that multiple people need to access and edit. That
      project ends up scrapped, and I'm left with two interesting pieces:
    </p>
    <ol>
      <li>
        A fully working proof of concept of post-quantum encryption and signing
        key generation, combined with a system to share encrypted data between
        multiple accounts.
      </li>
      <li>
        The unfinished business logic for a local-first cross-platform money
        management app.
      </li>
    </ol>
    <p>
      This is where my best friend (who shares some of my craziest projects)
      tells me “This could finance the house”, to which I reply “Surely
      someone's already done this”. I was wrong.
    </p>
    <aside>
      “This could finance the house” - my bestie<br />“Surely someone's already
      done this” - me being wrong
    </aside>
    <p>
      No one has made an end-to-end encrypted money tracking app. No one truly
      cares about our data. The more competitor apps I tested, the more I
      realized how average they were, and how they all wanted to log into my
      bank, spam me with emails and notifications, lock the most basic features
      behind paywalls, had terrible desktop experience and no proper
      synchronization.
    </p>
    <aside>
      No one has made an end-to-end encrypted money tracking app. No one truly
      cares about our data.
    </aside>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/wallet-devices.jpg"
      alt="naito Wallet on a desktop and a phone"
    ></clickable-image>
    <p>
      So yeah, that's naito Wallet: end-to-end encrypted money tracking for the
      many. I made the first app that actually protects your data, because as
      the operator, I mathematically cannot read any of it. The app is built to
      work offline-first, on any device, and if you're connected to the
      internet, it will sync in real-time, with your other devices or your
      (business) partners. The web app is free, forever, except for the sync
      feature, because that's the feature that costs me infrastructure. It has
      an open source APK for your Android custom ROM, for a slightly more native
      experience (although the web app also works on mobile), and it will soon
      be on the Play Store and App Store, mostly because I need money (the store
      apps do not have a free version).
    </p>
    <aside>
      As the operator, I mathematically cannot read any of your data.
    </aside>
    <p>
      I will release a second article in around a week talking about the juicy
      technical details of naito Wallet.
    </p>

    <h3>Call for beta testers</h3>
    <p>
      So you're thinking “Waw that sounds cool, can I test it right now?”, and
      the answer is “Yes please!”. It's actually the whole point of this blog
      post.
    </p>
    <p>
      From 15.12.2026 to 22.12.2026, we are running an open Beta. The app
      already went through a closed Alpha with a few QA testers. It is feature
      complete and ready for launch. The goal of the Beta is to put it into many
      more hands and see if we can fix any more bugs before the full launch.
      During the Beta, there is an additional button at the top left of the
      screen to quickly export logs and contact support (to report bugs or give
      feedback).
    </p>
    <clickable-image
      limit-size
      src="/images/articles/2026-12-16-why-i-made-naito-wallet/support-button.jpg"
      alt="The Beta button at the top left of the app"
      description="The blue button is only there during the Beta, to export logs and contact support"
    ></clickable-image>
    <p>
      I would really appreciate it if you could participate in the Beta. And if
      my blog has ever been useful to you, and/or if you like the app (which I'm
      sure you will, as I'm very proud of what I made), please save the date and
      subscribe to naito Wallet when it comes out on 22.12.2026, and let all
      your friends and family know about it. We will run an ads campaign for it,
      but there is nothing better than people who truly think the app is good
      telling their loved ones about it.
    </p>
    <aside>
      Join the Beta at <a href="https://naito.one/wallet">naito.one/wallet</a>
    </aside>
    <p>
      As thanks for being early adopters and reporting issues during the Beta,
      the first 15 people that sign up get 3 months free. No one else can sign
      up during this week, so either try the app offline (without account), or
      wait for 22.12.2026 if all the Beta seats are already taken!
    </p>
    <aside>The first 15 people that sign up get 3 months free.</aside>
    <p><br /></p>
    <p>
      Thank you so much for your support, it means the world to me. I will be in
      touch soon with more crazy projects. I'm not stopping here, so please buy
      the app to support me! With your financial support, I will be making other
      apps that no one bothered to make, finish my inspiring car project and
      share all details on this blog, then move on to building carbon and
      energy-negative housing (and share all details on this blog hihi).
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
      article: articles.en['2026-12-16-why-i-made-naito-wallet'],
    }
  },
}
</script>
