<template>
  <div class="row justify-content-md-center">
    <div class="col-md-4">
      <label for="all-goodies">All Goodies</label>
      <v-select class="max-height"
                id="loan-program"
                :options="allGoodies"
                v-model="selectedFromAllGoodies"
                :dropdown-should-open="dropdownShouldOpen">
        <template v-slot:option="option">
          {{option.googiesId}} - {{option.googiesName}}
        </template>
      </v-select>
    </div>
    <div class="col-md-2 mt-5">
      <div class="mt-2">
        <button class="button-arrow-padding" @click="addToFavorite">
          <i class="custom-icon next-caret" role="img" area-label="Add to Favorite" />
        </button>
      </div>
      <div>
        <button class="button-arrow-padding">
          <i class="custom-icon prev-caret" role="img" area-label="Remove from Favorite" />
        </button>
      </div>
    </div>
    <div class="col-md-4">
      <label for="loan-program">Loan Program</label>
      <v-select class="max-height"
                id="all-goodies"
                :options="favoriteGoodies"
                :reduce="l => l.googiesId"
                label="Select"
                v-model="selectedFavoriteGoodies"
                :dropdown-should-open="dropdownShouldOpen">
        <template v-slot:option="option">
          {{option.googiesId}} - {{option.googiesName}}
        </template>
      </v-select>
    </div>
  </div>
</template>

<script> 
import ReportService from '../services/reporting.services'
  export default {
    name: "UserGoogies",
    data() {
      return {
        allGoodies: [],
        favoriteGoodies: [],
        selectedFromAllGoodies: null,
        selectedFavoriteGoodies: null,
      }
    },
    created() {
      this.FetchAllGoodies();
      this.FetchFavoriteGoodies();
    },
    methods: {
      dropdownShouldOpen(VueSelect) {
        VueSelect.open = true;
        VueSelect.dropdownOpen = true;
        return VueSelect.open;
      },
      addToFavorite() {
        const objectToAdd = {
          "userId": 1,
          "googiesId": this.selectedFromAllGoodies.googiesId,
          "googiesName": this.selectedFromAllGoodies.googiesName,
        }

        const exists = this.favoriteGoodies.some(obj => obj.googiesId === this.selectedFromAllGoodies.googiesId);

        if (!exists) {
          this.favoriteGoodies.push(objectToAdd);
        } 

        // this.favoriteGoodies.push(objectToAdd);

        ReportService.FetchAllGoodies()
          .then((resp) => {
            this.allGoodies = resp.data;
          }).catch(() => {
            this.error_msg = 'Error get FetchAllGoodies'
          });
      },
      FetchAllGoodies() {
        ReportService.FetchAllGoodies()
          .then((resp) => {
            this.allGoodies = resp.data;
          }).catch(() => {
            this.error_msg = 'Error get FetchAllGoodies'
          });
      },
      FetchFavoriteGoodies() {
        ReportService.FetchFavoriteGoodies()
          .then((resp) => {
            this.favoriteGoodies = resp.data;
          }).catch(() => {
            this.error_msg = 'Error get FetchAllGoodies'
          });
      },
    }
  }
</script>
<style>
  .prev-caret,
  .next-caret {
    background: url(@/assets/custom_svg/left-arrow-svgrepo-com.svg) no-repeat center;
    width: 24px;
    height: 24px;
    max-width: 100%;
    object-fit: contain;
    display: block;
  }

  .next-caret {
    transform: rotate(180deg);
  }

  .button-arrow-padding {
    padding: 3px 8px;
  }
</style>


