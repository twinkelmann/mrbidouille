<template>
  <figure :title="alt" :class="beside ? 'beside' : 'w-full'">
    <a class="w-full h-full" :href="src"
      ><img
        :class="limitSize ? 'max-h-screen-20 mx-auto' : 'w-full'"
        :src="finalSrc"
        :alt="alt"
    /></a>
    <span v-text="description"></span>
  </figure>
</template>
<script>
import { insertInArray } from '../assets/utils'
export default {
  props: {
    src: String,
    alt: String,
    description: String,
    // show the image at its own size, no wider than the article and no taller than the screen, instead of stretching it to the article's width
    limitSize: Boolean,
    // show a small image beside the text that follows it on desktop, and small and centred on mobile
    beside: Boolean,
  },
  data() {
    return {
      // replace extension by png
      // add placeholder subfolder
      finalSrc: insertInArray(
        this.src
          .replace(/\.(\w){3,4}$/g, '.png')
          .split('/')
          .reverse(),
        1,
        'placeholder'
      )
        .reverse()
        .join('/'),
    }
  },
  mounted() {
    setTimeout(() => {
      this.finalSrc = this.src
    }, 0)
  },
}
</script>
