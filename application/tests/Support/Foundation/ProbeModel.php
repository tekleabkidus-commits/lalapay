<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Tenancy\BelongsToTenant;
use Illuminate\Database\Eloquent\Model;

/** Test-only consumer of the real Foundation scope; production models belong to module Infrastructure. */
class ProbeModel extends Model
{
    use BelongsToTenant;
    protected $table = 'e0_test.probe_records';
    protected $guarded = ['*'];
    public $timestamps = false;
}
