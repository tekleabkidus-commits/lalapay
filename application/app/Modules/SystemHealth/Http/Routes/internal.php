<?php

declare(strict_types=1);

use App\Modules\SystemHealth\Http\Controllers\HealthController;
use Illuminate\Support\Facades\Route;

Route::get('/health', HealthController::class)->name('internal.health');
