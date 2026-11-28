<?php

declare(strict_types=1);

use Illuminate\Support\Facades\Route;

// Owning guard: credential-signature; business surfaces remain denied until their E1/E9/E10 contract lands.
return static function (string $moduleRoutes): void {
    Route::prefix('provider')->middleware(['correlation', 'surface-disabled'])->group($moduleRoutes);
};
