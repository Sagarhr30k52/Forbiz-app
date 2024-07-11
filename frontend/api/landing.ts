

export default () -> {
    const baseUrl = 'baseUrl';
    return {
        getCatgories: () => {
            return await $fetch(`${baseUrl}landing/catgories/` {
                method: 'GET',
              });
        };
    }
}