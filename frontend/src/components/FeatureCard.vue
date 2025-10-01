<template>
  <div class="feature card">
    <h4>{{ title }}</h4>
    <p class="muted">{{ text }}</p>
  </div>
</template>

<script>
export default { props: { title:String, text:String } };
</script>

<style scoped>
.feature{ padding:14px; min-height:100px; }
.feature h4{ margin:0 0 8px; }
.muted{ color:#64748b; font-size:.95rem; }
</style>
