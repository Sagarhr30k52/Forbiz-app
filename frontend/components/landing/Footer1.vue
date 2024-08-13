<template>
  <footer>
    <div class="footer-content">
      <section class="footer-section">
        <ul>
          <li><a class="firstHeader">Sign up. Access Gigs. Get paid.</a></li>
          <li style="margin-top: 60px;"><a class="btn">sign Up</a></li>
        </ul>
      </section>
      <section class="footer-section">
        <p class="header">Top jobs</p>
        <ul>
          <li>Delivery Driver</li>
          <li>Retail Sales Associate</li>
          <li>Cook</li>
          <li>Substitute Teacher</li>
          <li>Maintenance Technician</li>
          <li>Shift Lead</li>
          <li>Restaurant Team Member</li>
          <li>Server</li>
          <li>Grocery Clerk</li>
          <li>Delivery Van Driver</li>
        </ul>
      </section>
      <section class="footer-section">
        <p class="header">Top cities</p>
        <ul>
          <li>New York</li>
          <li>Houston</li>
          <li>Los Angeles</li>
          <li>Atlanta</li>
          <li>Austin</li>
          <li>San Antonio</li>
          <li>Minneapolis</li>
          <li>Dallas</li>
          <li>Nashville</li>
          <li>Las Vegas</li>
        </ul>
      </section>
      <section class="footer-section">
        <p class="header">Top categories</p>
        <ul>
          <li>Food & Restaurants</li>
          <li>Transportation</li>
          <li>Retail</li>
          <li>Education & Tutoring</li>
          <li>Installation & Maintenance</li>
          <li>Cleaning & Sanitation</li>
          <li>Warehouse & Stocking</li>
          <li>Administration & Office Support</li>
          <li>Customer Service & Support</li>
          <li>Hotels & Hospitality</li>
        </ul>
      </section>
      <section>
        <ul>
        
        </ul>
      </section>
    </div>
  </footer>
</template>

<script>
export default {
  name: "Footer",
};
</script>

<style scoped>
.btn
{
    height: 38px;
    padding-left: 0.75rem;
    padding-right: 0.75rem;
    font-size: 13px;
    text-decoration: none;
     background-color: red;
     border-radius: 10px;
     color:black;
     margin-top: 50px;
}
/* need to comment out */
footer {
  background-color: #111;
  color: white;
  padding: 20px;
  text-align: center;
  border-radius: 6px;
}
.firstHeader{
    font-size: 28px;
    font-weight: 500;
    color: white;
}
.header{
    font-size: 1.25rem;
    color: #dbdbd6;
    text-align: justify
}
.footer-content {
  display: flex;
  justify-content: space-around;
  flex-wrap: wrap;
  border-radius: 10px;
}

.footer-section {
  width: 200px;
  margin: 10px;
}

.footer-section h3 {
  border-bottom: 1px solid white;
  padding-bottom: 5px;
  margin-bottom: 10px;
}

.footer-section ul {
  list-style-type: none;
  padding: 0;
  color: #dbdbd6;
  text-align: justify;
}

.footer-section ul li {
  margin: 5px 0;
  font-size: 13px;
  color: #dbdbd6;
  text-align: justify;
}

.footer-section ul li a {
  color: white;
  text-decoration: none;
}

.footer-section ul li a:hover {
  text-decoration: underline;
}
</style>
