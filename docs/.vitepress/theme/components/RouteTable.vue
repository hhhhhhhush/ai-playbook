<template>
  <div class="ap-routes">
    <table>
      <thead>
        <tr>
          <th>路线</th>
          <th>适合谁</th>
          <th>怎么走</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="r in routes" :key="r.id">
          <td><strong>{{ r.name }}</strong></td>
          <td>{{ r.who }}</td>
          <td>
            <span class="ap-route-seq">{{ seq(r.chapters) }}</span>
            <span v-if="r.optional && r.optional.length" class="ap-route-extra">
              选读：{{ seq(r.optional) }}
            </span>
            <span v-if="r.skip && r.skip.length" class="ap-route-extra">
              跳过：{{ seq(r.skip) }}
            </span>
            <span class="ap-route-note">{{ r.note }}</span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup lang="ts">
import ROUTES from '../data/routes.json'

const routes = ROUTES.routes

function seq(ids: string[]) {
  return ids
    .map((id) => String(Number(id.replace('ch', ''))))
    .join(' → ')
}
</script>

<style scoped>
.ap-routes {
  overflow-x: auto;
  margin: 14px 0 22px;
}
.ap-routes table {
  width: 100%;
  display: table;
  font-size: 13px;
}
.ap-routes th,
.ap-routes td {
  padding: 8px 10px;
  border-bottom: 1px solid var(--vp-c-divider);
  text-align: left;
  vertical-align: top;
}
.ap-route-seq {
  display: inline-block;
  white-space: nowrap;
  font-weight: 600;
}
.ap-route-extra {
  display: block;
  margin-top: 3px;
  font-size: 12px;
  color: var(--vp-c-text-2);
  white-space: nowrap;
}
.ap-route-note {
  display: block;
  margin-top: 5px;
  font-size: 12px;
  line-height: 1.65;
  color: var(--vp-c-text-2);
}
</style>
