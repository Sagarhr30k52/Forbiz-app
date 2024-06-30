import { defineStore } from 'pinia'

export const useMainStore = defineStore('mainStore', () => {
  const egList = ref(['youtube', 'twitch'])

  function addValueToEGList(value: string) {    
    egList.value.push(value)
  }

  return { addValueToEGList, egList }
})