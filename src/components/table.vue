<template>
  <div class="glass-card p-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h5 class="fw-bold text-white mb-0">High-Contrast Readable Table</h5>
      <span class="badge bg-primary text-white rounded-pill px-3 py-2">.table-readable</span>
    </div>

    <div class="table-responsive">
      <!-- Using .table-readable, .table-hover, and .table-striped -->
      <table class="table table-hover table-striped table-readable align-middle mb-0">
        <thead>
          <tr>
            <th scope="col"># ID</th>
            <th scope="col">Full Name</th>
            <th scope="col">Department</th>
            <th scope="col">Status</th>
            <th scope="col" class="text-end">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td class="fw-semibold text-muted">#{{ user.id }}</td>
            <td>
              <div class="d-flex align-items-center gap-3">
                <img :src="`https://ui-avatars.com/api/?name=${user.name}&background=random`" 
                     class="rounded-circle border" 
                     width="32" height="32" alt="Avatar" />
                <span class="fw-medium text-dark">{{ user.name }}</span>
              </div>
            </td>
            <td>{{ user.department }}</td>
            <td>
              <span :class="`badge rounded-pill badge-readable bg-${user.statusColor} px-3 py-1`">
                {{ user.status }}
              </span>
            </td>
            <td class="text-end">
              <button class="btn btn-sm btn-outline-primary rounded-pill px-3">
                View
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const users = ref([
  { id: '1001', name: 'Alice Johnson', department: 'Engineering', status: 'Active', statusColor: 'success' },
  { id: '1002', name: 'Robert Smith', department: 'Human Resources', status: 'On Leave', statusColor: 'warning' },
  { id: '1003', name: 'Michael Brown', department: 'Finance', status: 'Active', statusColor: 'success' },
  { id: '1004', name: 'Emily Davis', department: 'Marketing', status: 'Inactive', statusColor: 'secondary' },
]);
</script>
