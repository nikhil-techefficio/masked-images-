// JSON data
const data = {
  categories: [
    {
      name: "Electronics",
      subcategories: [
        { name: "Mobile Phones", items: ["iPhone 13", "Samsung Galaxy S21", "OnePlus 9"] },
        { name: "Laptops", items: ["MacBook Pro", "Dell XPS", "Lenovo ThinkPad"] }
      ]
    },
    {
      name: "Home Appliances",
      subcategories: [
        { name: "Refrigerators", items: ["LG Refrigerator", "Samsung Refrigerator", "Whirlpool"] },
        { name: "Washing Machines", items: ["Bosch Washer", "IFB Front Load", "Samsung Top Load"] }
      ]
    },
    {
      name: "restroom",
      subcategories: [
        { name: "shower", items: ["LG Refrigerator", "Samsung Refrigerator", "Whirlpool"] },
        { name: "Washing Machines", items: ["Bosch Washer", "IFB Front Load", "Samsung Top Load"] },
        { name: "Tub Bath", items: ["Bosch Washer", "IFB Front Load", "Samsung Top Load"] }
      ]
    }
  ]
};

// DOM Elements
const categoriesDropdown = document.getElementById('categories');
const subcategoriesDropdown = document.getElementById('subcategories');
const itemsDropdown = document.getElementById('items');

// Initialize categories
function initializeCategories() {
  data.categories.forEach(category => {
    const option = document.createElement('option');
    option.value = category.name;
    option.textContent = category.name;
    categoriesDropdown.appendChild(option);
  });
}

// Populate subcategories based on selected category
function populateSubcategories() {
  const selectedCategory = categoriesDropdown.value;
  subcategoriesDropdown.innerHTML = '<option value="">Select a Subcategory</option>';
  itemsDropdown.innerHTML = '<option value="">Select an Item</option>';

  if (selectedCategory) {
    const category = data.categories.find(cat => cat.name === selectedCategory);
    category.subcategories.forEach(subcategory => {
      const option = document.createElement('option');
      option.value = subcategory.name;
      option.textContent = subcategory.name;
      subcategoriesDropdown.appendChild(option);
    });
  }
}

// Populate items based on selected subcategory
function populateItems() {
  const selectedCategory = categoriesDropdown.value;
  const selectedSubcategory = subcategoriesDropdown.value;
  itemsDropdown.innerHTML = '<option value="">Select an Item</option>';

  if (selectedCategory && selectedSubcategory) {
    const category = data.categories.find(cat => cat.name === selectedCategory);
    const subcategory = category.subcategories.find(sub => sub.name === selectedSubcategory);
    subcategory.items.forEach(item => {
      const option = document.createElement('option');
      option.value = item;
      option.textContent = item;
      itemsDropdown.appendChild(option);
    });
  }
}

// Event Listeners
categoriesDropdown.addEventListener('change', populateSubcategories);
subcategoriesDropdown.addEventListener('change', populateItems);

// Initialize on page load
initializeCategories();
