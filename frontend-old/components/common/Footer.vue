<template>
  <q-footer class="bg-white text-dark q-pa-lg">
    <!-- Main Content Row -->
    <div class="row q-col-gutter-xl">
      <!-- Logo and Tagline Section - Modified to be inline -->
      <div class="col-12 col-md-3">
        <div class="q-ml-lg">
          <img
            src="@/assets/images/logo.jpeg"
            alt="Forbiz Logo"
            style="width: 100px"
          />
          <div class="text-grey-7 q-mt-sm">Automate any workflow with AI.</div>

          <!-- Social Icons -->
          <div class="row q-mt-md">
            <q-btn
              v-for="icon in socialIcons"
              :key="icon.name"
              flat
              round
              :href="icon.link"
              class="q-mr-sm"
              color="grey-7"
            >
              <q-icon :name="icon.icon" size="sm" />
            </q-btn>
          </div>
        </div>
      </div>

      <!-- Navigation Links - Modified hover styles -->
      <!-- Popular Use Cases -->
      <div class="col-6 col-sm-6 col-md-2">
        <div class="text-weight-bold q-mb-md q-pl-md">Popular Use Cases</div>
        <q-list dense padding>
          <q-item
            v-for="link in popularUseLinks"
            :key="link.label"
            :to="link.link"
            class="footer-link"
          >
            <q-item-section>{{ link.label }}</q-item-section>
          </q-item>
        </q-list>
      </div>

      <!-- Resources -->
      <div class="col-16 col-sm-6 col-md-2">
        <div class="text-weight-bold q-mb-md q-pl-md">Resources</div>
        <q-list dense padding>
          <q-item
            v-for="link in resourceLinks"
            :key="link.label"
            :to="link.link"
            class="footer-link"
          >
            <q-item-section>{{ link.label }}</q-item-section>
          </q-item>
        </q-list>
      </div>

      <!-- Company -->
      <div class="col-6 col-sm-6 col-md-2">
        <div class="text-weight-bold q-mb-md q-pl-md">Company</div>
        <q-list dense padding>
          <q-item
            v-for="link in companyLinks"
            :key="link.label"
            :to="link.link"
            class="footer-link"
          >
            <q-item-section>{{ link.label }}</q-item-section>
          </q-item>
        </q-list>
      </div>

      <!-- Legal -->
      <div class="col-6 col-sm-6 col-md-2">
        <div class="text-weight-bold q-mb-md q-pl-md">Legal</div>
        <q-list dense padding>
          <q-item
            v-for="link in legalLinks"
            :key="link.label"
            :to="link.link"
            class="footer-link"
          >
            <q-item-section>{{ link.label }}</q-item-section>
          </q-item>
        </q-list>
      </div>
    </div>

    <!-- Footer Bottom -->
    <div class="row q-mt-xl items-center text-grey-7">
      <div class="col-12 col-md-6">
        <div>founders@gumloop.com</div>
        <div>Made with ❤️ in Vancouver, Canada</div>
      </div>
      <div class="col-12 col-md-6 text-right">
        © 2025 AgentHub Inc. All rights reserved.
      </div>
    </div>
  </q-footer>
</template>

<script setup>
const socialIcons = [
  { name: "youtube", icon: "fab fa-youtube", link: "#" },
  { name: "linkedin", icon: "fab fa-linkedin", link: "#" },
  { name: "discord", icon: "fab fa-discord", link: "#" },
  { name: "twitter", icon: "fab fa-twitter", link: "#" },
  { name: "medium", icon: "fab fa-medium", link: "#" },
];

const popularUseLinks = [
  { label: "Chrome Extension", link: "#" },
  { label: "Web Scraping", link: "#" },
  { label: "SEO Automation", link: "#" },
  { label: "Document Processing", link: "#" },
];

const resourceLinks = [
  { label: "Youtube Channel", link: "#" },
  { label: "Pricing", link: "#" },
  { label: "Documentation", link: "#" },
  { label: "Discord Community", link: "#" },
  { label: "Changelog", link: "#" },
];

const companyLinks = [
  { label: "Wall Of Love", link: "#" },
  { label: "Careers", link: "#" },
  { label: "About", link: "#" },
  { label: "Handbook", link: "#" },
  { label: "Blog", link: "#" },
  { label: "Hacker News", link: "#" },
  { label: "Gumloop vs Zapier", link: "#" },
  { label: "Gumloop vs Make", link: "#" },
];

const legalLinks = [
  { label: "Privacy", link: "#" },
  { label: "Terms", link: "#" },
  { label: "Trust", link: "#" },
];
</script>

<style scoped>
.q-footer {
  border-top: 1px solid #e0e0e0;
}

.footer-link {
  color: #666;
  transition: color 0.3s ease;
  cursor: pointer;
  background: transparent !important;
}

.footer-link:hover {
  color: var(--q-secondary);
  background: transparent !important;
  font-weight: 500;
}

/* body.desktop .q-hoverable:hover > .q-focus-helper {
  background: transparent !important;
}

body.desktop .q-hoverable:hover > .q-focus-helper::before {
  background: transparent !important;
} */
</style>
