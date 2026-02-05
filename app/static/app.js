const API_BASE = 'http://127.0.0.1:8000';

// Navigation
document.querySelectorAll('.nav-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const section = btn.dataset.section;
        
        // Update active nav button
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        // Update active section
        document.querySelectorAll('.content-section').forEach(s => s.classList.remove('active'));
        document.getElementById(`${section}-section`).classList.add('active');
        
        // Load data for the section
        if (section === 'users') loadUsers();
        if (section === 'categories') loadCategories();
        if (section === 'products') {
            loadProducts();
            loadCategoriesForDropdown();
        }
    });
});

// Notification system
function showNotification(message, isError = false) {
    const notification = document.getElementById('notification');
    notification.textContent = message;
    notification.className = 'notification' + (isError ? ' error' : '');
    notification.style.display = 'block';
    
    setTimeout(() => {
        notification.style.display = 'none';
    }, 3000);
}

// Users
async function loadUsers() {
    try {
        const response = await fetch(`${API_BASE}/users`);
        const users = await response.json();
        
        const container = document.getElementById('users-list');
        
        if (users.length === 0) {
            container.innerHTML = '<div class="empty-state"><h3>No users yet</h3><p>Create your first user to get started</p></div>';
            return;
        }
        
        container.innerHTML = users.map(user => `
            <div class="card">
                <div class="card-header">
                    <div class="card-title">${user.full_name}</div>
                    <div class="card-badge">#${user.id}</div>
                </div>
                <div class="card-content">
                    <p><strong>Email:</strong> ${user.email}</p>
                </div>
                <div class="card-meta">
                    Created: ${new Date(user.created_at).toLocaleDateString()}
                </div>
            </div>
        `).join('');
    } catch (error) {
        showNotification('Failed to load users', true);
    }
}

function showUserForm() {
    document.getElementById('user-form').style.display = 'block';
}

function hideUserForm() {
    document.getElementById('user-form').style.display = 'none';
    document.getElementById('create-user-form').reset();
}

document.getElementById('create-user-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        email: document.getElementById('user-email').value,
        full_name: document.getElementById('user-fullname').value,
        password: document.getElementById('user-password').value
    };
    
    try {
        const response = await fetch(`${API_BASE}/users`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            showNotification('User created successfully!');
            hideUserForm();
            loadUsers();
        } else {
            const error = await response.json();
            showNotification(error.detail || 'Failed to create user', true);
        }
    } catch (error) {
        showNotification('Failed to create user', true);
    }
});

// Categories
async function loadCategories() {
    try {
        const response = await fetch(`${API_BASE}/categories`);
        const categories = await response.json();
        
        const container = document.getElementById('categories-list');
        
        if (categories.length === 0) {
            container.innerHTML = '<div class="empty-state"><h3>No categories yet</h3><p>Create categories to organize your products</p></div>';
            return;
        }
        
        container.innerHTML = categories.map(cat => `
            <div class="card">
                <div class="card-header">
                    <div class="card-title">${cat.name}</div>
                    <div class="card-badge">#${cat.id}</div>
                </div>
                <div class="card-content">
                    <p>${cat.description || 'No description'}</p>
                </div>
                <div class="card-meta">
                    Created: ${new Date(cat.created_at).toLocaleDateString()}
                </div>
            </div>
        `).join('');
    } catch (error) {
        showNotification('Failed to load categories', true);
    }
}

function showCategoryForm() {
    document.getElementById('category-form').style.display = 'block';
}

function hideCategoryForm() {
    document.getElementById('category-form').style.display = 'none';
    document.getElementById('create-category-form').reset();
}

document.getElementById('create-category-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById('category-name').value,
        description: document.getElementById('category-description').value || null
    };
    
    try {
        const response = await fetch(`${API_BASE}/categories`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            showNotification('Category created successfully!');
            hideCategoryForm();
            loadCategories();
        } else {
            const error = await response.json();
            showNotification(error.detail || 'Failed to create category', true);
        }
    } catch (error) {
        showNotification('Failed to create category', true);
    }
});

// Products
async function loadProducts() {
    try {
        const response = await fetch(`${API_BASE}/products`);
        const products = await response.json();
        
        const container = document.getElementById('products-list');
        
        if (products.length === 0) {
            container.innerHTML = '<div class="empty-state"><h3>No products yet</h3><p>Add products to your store</p></div>';
            return;
        }
        
        container.innerHTML = products.map(product => `
            <div class="card">
                <div class="card-header">
                    <div class="card-title">${product.name}</div>
                    <div class="card-badge">$${parseFloat(product.price).toFixed(2)}</div>
                </div>
                <div class="card-content">
                    <p>${product.description || 'No description'}</p>
                    <p style="margin-top: 10px;">
                        <strong>Stock:</strong> ${product.stock} units<br>
                        ${product.sku ? `<strong>SKU:</strong> ${product.sku}<br>` : ''}
                        ${product.category_id ? `<strong>Category:</strong> #${product.category_id}<br>` : ''}
                        ${product.owner_id ? `<strong>Owner:</strong> #${product.owner_id}` : ''}
                    </p>
                </div>
                <div class="card-meta">
                    Created: ${new Date(product.created_at).toLocaleDateString()}
                </div>
            </div>
        `).join('');
    } catch (error) {
        showNotification('Failed to load products', true);
    }
}

async function loadCategoriesForDropdown() {
    try {
        const response = await fetch(`${API_BASE}/categories`);
        const categories = await response.json();
        
        const select = document.getElementById('product-category');
        select.innerHTML = '<option value="">-- None --</option>' + 
            categories.map(cat => `<option value="${cat.id}">${cat.name}</option>`).join('');
    } catch (error) {
        console.error('Failed to load categories for dropdown');
    }
}

function showProductForm() {
    document.getElementById('product-form').style.display = 'block';
}

function hideProductForm() {
    document.getElementById('product-form').style.display = 'none';
    document.getElementById('create-product-form').reset();
}

document.getElementById('create-product-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const categoryId = document.getElementById('product-category').value;
    const ownerId = document.getElementById('product-owner').value;
    
    const data = {
        name: document.getElementById('product-name').value,
        description: document.getElementById('product-description').value || null,
        price: parseFloat(document.getElementById('product-price').value),
        stock: parseInt(document.getElementById('product-stock').value),
        sku: document.getElementById('product-sku').value || null,
        category_id: categoryId ? parseInt(categoryId) : null,
        owner_id: ownerId ? parseInt(ownerId) : null
    };
    
    try {
        const response = await fetch(`${API_BASE}/products`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        
        if (response.ok) {
            showNotification('Product created successfully!');
            hideProductForm();
            loadProducts();
        } else {
            const error = await response.json();
            showNotification(error.detail || 'Failed to create product', true);
        }
    } catch (error) {
        showNotification('Failed to create product', true);
    }
});

// Initial load
loadUsers();
