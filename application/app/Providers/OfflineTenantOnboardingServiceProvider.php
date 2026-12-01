<?php

declare(strict_types=1);

namespace App\Providers;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\ProtectedReasonSeedReader;
use Illuminate\Contracts\Foundation\Application;
use Illuminate\Database\Connection;
use Illuminate\Support\ServiceProvider;

/** Opt-in composition for the offline, read-only onboarding inspection. */
final class OfflineTenantOnboardingServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        $this->app->bind(TenantSeedVerificationReader::class, static function (Application $app): TenantSeedVerificationReader {
            $primary = $app->make(Connection::class);
            $context = $app->make(TenantContext::class);
            $reasons = new ProtectedReasonSeedReader($context);
            return new TenantSeedVerificationReader($primary, $context, [
                OnboardingSeedGroup::ProtectedWithdrawalReasons->name => $reasons->inspect(...),
            ]);
        });
    }
}
