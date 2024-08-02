

export default () => {
    const baseUrl = 'baseUrl';
    return {
        getCategories: async () => {
            return await $fetch(`${baseUrl}landing/catgories/`, {
                method: 'GET',
              });
        }
    }
}


// top down
// frontend/pages/index.vue : code to call the store function
// Store will have a function

// api