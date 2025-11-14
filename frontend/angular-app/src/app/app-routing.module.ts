import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { HomeComponent } from './pages/home/home.component';
import { PlanTripComponent } from './pages/plan-trip/plan-trip.component';

const routes: Routes = [
  { path: '', component: HomeComponent },
  { path: 'plan', component: PlanTripComponent },
  { path: '**', redirectTo: '' }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
