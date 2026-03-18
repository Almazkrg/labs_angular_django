import { Component, Input, OnChanges, SimpleChanges } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Product } from '../../models/product.model';
import { ProductItemComponent } from '../product-item/product-item.component';

@Component({
  selector: 'app-product-list',
  standalone: true,
  imports: [CommonModule, ProductItemComponent],
  templateUrl: './product-list.component.html',
  styleUrl: './product-list.component.css',
})
export class ProductListComponent implements OnChanges {
  @Input() products: Product[] = [];
  visibleProducts: Product[] = [];
  
  minRatingProduct: Product | null = null;

  ngOnChanges(changes: SimpleChanges): void {
    if (changes['products']) {
      this.visibleProducts = [...(this.products ?? [])];
      this.minRatingProduct = null;
    }
  }

  handleDelete(productId: number): void {
    this.visibleProducts = this.visibleProducts.filter(
      (product) => product.id !== productId
    );
    this.minRatingProduct = null;
  }
  findLowestRating(): void {
    if (this.visibleProducts.length === 0) return;
    this.minRatingProduct = this.visibleProducts.reduce((prev, curr) => {
      return (prev.rating < curr.rating) ? prev : curr;
    });
  }
}