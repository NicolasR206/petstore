<template>
  <div class="stat card">
    <div class="stat-left">
      <div class="icon" aria-hidden="true">{{ icon }}</div>
      <div class="stat-info">
        <div class="value">{{ value }}</div>
        <div class="label">{{ title }}</div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: {
    title: { type: String, required: true },
    value: { type: [String, Number], default: 0 },
    icon: { type: String, default: 'ℹ️' }
  }
};
</script>

<style scoped>
.stat{ padding:12px; display:flex; align-items:center; min-width:160px; }
.icon{ font-size:1.6rem; margin-right:10px; }
.value{ font-size:1.2rem; font-weight:800; }
.label{ color:#64748b; font-size:.9rem; }
</style>
