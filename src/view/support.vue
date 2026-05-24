<script setup>
import { ref, computed } from "vue";
import Sidebar from "../components/sidebar.vue";
import Navbar from "../components/navbar.vue";
import Footer from "../components/footer.vue";

const searchQuery = ref("");

const faqs = [
  {
    id: 1,
    question: "How do I add new hardware to the inventory?",
    answer: "Navigate to the Equipment page from the sidebar. Click on the 'Add Hardware' button at the top right, fill in the required fields such as CKT Number, Type, and Model, and click 'Save Hardware'. You can also upload reference photos.",
    category: "inventory"
  },
  {
    id: 2,
    question: "How do I assign hardware to an employee?",
    answer: "Go to the Deployments page. Click 'Add Employee', fill in their details (3-digit code, name, department), and then use the 'Tag Equipment' button to select hardware from the available inventory. Only items marked as 'SPARE' are typically available for tagging.",
    category: "deployment"
  },
  {
    id: 3,
    question: "Can I generate a receipt for deployed equipment?",
    answer: "Yes. When editing or viewing a deployment record, click the 'Acknowledgement Receipt' button. A modal will open allowing the employee to securely sign, which you can then print or save as a PDF.",
    category: "deployment"
  },
  {
    id: 4,
    question: "How do I change my password or account details?",
    answer: "Click on 'Settings' in the sidebar or from the top navigation dropdown. In the Settings page, you can update your profile information and securely change your password under the Security tab.",
    category: "account"
  },
  {
    id: 5,
    question: "What does the 'Scrap' or 'Spare' designation mean?",
    answer: "Hardware designations help track the state of items. 'Spare' means the item is working and available for deployment. 'Scrap' means the item is broken beyond repair and removed from active circulation. 'Assigned' means the item is currently deployed to a team member.",
    category: "inventory"
  }
];

const filteredFaqs = computed(() => {
  const query = searchQuery.value.toLowerCase().trim();
  if (!query) return faqs;
  return faqs.filter(faq => 
    faq.question.toLowerCase().includes(query) || 
    faq.answer.toLowerCase().includes(query)
  );
});

const openFaq = ref(null);
const toggleFaq = (id) => {
  openFaq.value = openFaq.value === id ? null : id;
};
</script>

<template>
  <div class="container-fluid">
    <div class="row">
      <Sidebar />
      <main class="col-md-10 ms-sm-auto px-4 py-4">
        <Navbar />

        <!-- Page Header -->
        <div class="d-flex align-items-center justify-content-between mb-4">
          <div>
            <h4 class="fw-bold text-white mb-1 tracking-wide">
              <i class="bi bi-life-preserver text-primary me-2"></i>Help & Support
            </h4>
            <p class="text-white text-opacity-75 small mb-0">
              Find answers, user guides, and contact information
            </p>
          </div>
        </div>

        <!-- Search Bar & Tips -->
        <div class="row g-4 mb-4">
          <div class="col-md-8">
            <div class="glass-card p-4 h-100">
              <h6 class="fw-bold text-white mb-3">How can we help you today?</h6>
              <div class="input-group">
                <span class="input-group-text border-light-subtle bg-transparent text-white text-opacity-75">
                  <i class="bi bi-search"></i>
                </span>
                <input 
                  v-model="searchQuery" 
                  type="text" 
                  class="form-control border-light-subtle shadow-none bg-transparent text-white" 
                  placeholder="Search for answers or topics..." 
                />
              </div>
            </div>
          </div>
          <div class="col-md-4">
            <div class="glass-card p-4 h-100 d-flex flex-column justify-content-center border-start border-4 border-info">
              <div class="d-flex align-items-center gap-3">
                <i class="bi bi-lightbulb-fill text-warning fs-3" style="text-shadow: 0 0 10px rgba(245, 158, 11, 0.5);"></i>
                <div>
                  <h6 class="fw-bold text-white mb-1">Quick Tip</h6>
                  <p class="text-white text-opacity-75 small mb-0">Use the search bar above to instantly filter through the frequently asked questions.</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="row g-4 mb-5">
          <!-- FAQ Section -->
          <div class="col-lg-8">
            <div class="glass-card p-0 overflow-hidden h-100">
              <div class="border-bottom border-light border-opacity-10 p-4">
                <h6 class="fw-bold text-white mb-0">
                  <i class="bi bi-question-circle-fill text-primary me-2"></i>Frequently Asked Questions
                </h6>
              </div>
              <div class="p-4">
                <div v-if="filteredFaqs.length === 0" class="text-center py-5">
                  <i class="bi bi-search d-block fs-1 text-white text-opacity-25 mb-3"></i>
                  <p class="text-white text-opacity-75">No results found for "{{ searchQuery }}"</p>
                </div>
                
                <div class="accordion custom-accordion" id="faqAccordion">
                  <div v-for="faq in filteredFaqs" :key="faq.id" class="accordion-item mb-3 rounded-3 overflow-hidden">
                    <h2 class="accordion-header">
                      <button 
                        class="accordion-button fw-semibold shadow-none" 
                        :class="{ 'collapsed': openFaq !== faq.id }"
                        type="button" 
                        @click="toggleFaq(faq.id)"
                      >
                        {{ faq.question }}
                      </button>
                    </h2>
                    <div class="accordion-collapse collapse" :class="{ 'show': openFaq === faq.id }">
                      <div class="accordion-body text-white text-opacity-75 border-top border-light border-opacity-10 pt-3">
                        {{ faq.answer }}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Documentation & Contact -->
          <div class="col-lg-4">
            <div class="d-flex flex-column gap-4">
              <!-- Documentation -->
              <div class="glass-card p-0 overflow-hidden">
                <div class="border-bottom border-light border-opacity-10 p-4 bg-primary bg-opacity-10">
                  <h6 class="fw-bold text-white mb-0">
                    <i class="bi bi-book-fill text-primary me-2"></i>User Guide
                  </h6>
                </div>
                <div class="p-4">
                  <div class="d-flex align-items-start gap-3 mb-4">
                    <div class="bg-primary bg-opacity-25 p-2 rounded-3">
                      <i class="bi bi-grid-1x2-fill text-primary"></i>
                    </div>
                    <div>
                      <h6 class="fw-semibold text-white mb-1">Dashboard Overview</h6>
                      <p class="text-white text-opacity-50 small mb-0">High-level view of system metrics and hardware stats.</p>
                    </div>
                  </div>
                  <div class="d-flex align-items-start gap-3 mb-4">
                    <div class="bg-success bg-opacity-25 p-2 rounded-3">
                      <i class="bi bi-pc-display-horizontal text-success"></i>
                    </div>
                    <div>
                      <h6 class="fw-semibold text-white mb-1">Managing Data</h6>
                      <p class="text-white text-opacity-50 small mb-0">Learn how to add, edit, and safely delete hardware items.</p>
                    </div>
                  </div>
                  <div class="d-flex align-items-start gap-3">
                    <div class="bg-info bg-opacity-25 p-2 rounded-3">
                      <i class="bi bi-gear-fill text-info"></i>
                    </div>
                    <div>
                      <h6 class="fw-semibold text-white mb-1">Settings Page</h6>
                      <p class="text-white text-opacity-50 small mb-0">Guide on securing your account and updating preferences.</p>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Contact Support -->
              <div class="glass-card p-0 overflow-hidden">
                <div class="border-bottom border-light border-opacity-10 p-4">
                  <h6 class="fw-bold text-white mb-0">
                    <i class="bi bi-headset text-success me-2"></i>Contact Support
                  </h6>
                </div>
                <div class="p-4">
                  <p class="text-white text-opacity-75 small mb-4">
                    If you can't find what you're looking for, feel free to reach out to our IT support team directly.
                  </p>
                  
                  <div class="d-flex align-items-center gap-3 mb-3">
                    <i class="bi bi-envelope-fill text-muted fs-4"></i>
                    <div>
                      <div class="small text-white text-opacity-50 text-uppercase tracking-wider" style="font-size: 10px;">Email Support</div>
                      <a href="mailto:support@ckt-hardware.com" class="fw-semibold text-primary text-decoration-none">support@ckt-hardware.com</a>
                    </div>
                  </div>
                  
                  <div class="d-flex align-items-center gap-3 mb-4">
                    <i class="bi bi-telephone-fill text-muted fs-4"></i>
                    <div>
                      <div class="small text-white text-opacity-50 text-uppercase tracking-wider" style="font-size: 10px;">Phone Support</div>
                      <div class="fw-semibold text-white">Local: +63 123 456 7890</div>
                    </div>
                  </div>

                  <a href="mailto:support@ckt-hardware.com" class="btn btn-outline-glow w-100 rounded-pill fw-semibold shadow-sm hover-lift">
                    <i class="bi bi-send-fill me-2"></i>Send an Email
                  </a>
                </div>
              </div>
            </div>
          </div>
        </div>

        <Footer />
      </main>
    </div>
  </div>
</template>

<style scoped>
/* Custom Accordion Styles for Dark Theme */
.custom-accordion .accordion-item {
  background-color: rgba(0, 0, 0, 0.2) !important;
  border: 1px solid rgba(255, 255, 255, 0.05);
}
.custom-accordion .accordion-button {
  background-color: transparent !important;
  color: var(--text-main) !important;
  transition: var(--transition-smooth);
}
.custom-accordion .accordion-button:not(.collapsed) {
  background-color: rgba(0, 242, 254, 0.1) !important;
  color: var(--neon-blue) !important;
  box-shadow: inset 0 -1px 0 rgba(255, 255, 255, 0.1);
}
.custom-accordion .accordion-button:focus {
  border-color: rgba(0, 242, 254, 0.5);
  box-shadow: 0 0 0 0.25rem rgba(0, 242, 254, 0.25);
}

/* Fix Bootstrap Accordion Icons for dark theme */
.custom-accordion .accordion-button::after {
  filter: invert(1) grayscale(100%) brightness(200%);
}
.custom-accordion .accordion-button:not(.collapsed)::after {
  filter: invert(0.5) sepia(1) saturate(5) hue-rotate(175deg);
}
</style>
